"""Code-SDR V2 inspection: report nominal rectangular SMA land clipping, not RF sign-off."""
import argparse
import hashlib
import json
import pathlib
import sys

import pcbnew

TARGETS = ("J50", "J60", "J61", "J62", "J63")
MM = pcbnew.ToMM


def corners(rect):
    return tuple(MM(v) for v in (rect.GetX(), rect.GetY(), rect.GetRight(), rect.GetBottom()))


def area(rect):
    return max(0.0, rect[2] - rect[0]) * max(0.0, rect[3] - rect[1])


def overlap(a, b):
    return max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])


def nominal_outline(board):
    if any(s.GetLayer() == pcbnew.Edge_Cuts
           for f in board.GetFootprints() for s in f.GraphicalItems()):
        raise ValueError("footprint-local Edge.Cuts are not supported by this rectangular audit")
    edges = [s for s in board.GetDrawings() if s.GetLayer() == pcbnew.Edge_Cuts]
    if len(edges) != 4 or any(s.GetShape() != pcbnew.SHAPE_T_SEGMENT for s in edges):
        raise ValueError("expected four straight rectangular outline segments")
    raw = []
    for s in edges:
        aa, zz = s.GetStart(), s.GetEnd()
        a, z = (aa.x, aa.y), (zz.x, zz.y)
        if a == z or (a[0] != z[0] and a[1] != z[1]):
            raise ValueError("outline is not an axis-aligned rectangle")
        raw.append(frozenset((a, z)))
    xs = sorted({v[0] for line in raw for v in line})
    ys = sorted({v[1] for line in raw for v in line})
    if len(xs) != 2 or len(ys) != 2:
        raise ValueError("outline is not a closed rectangular boundary")
    ll, rr, tt, bb = xs[0], xs[1], ys[0], ys[1]
    expected = {frozenset((a, z)) for a, z in [
        ((ll, tt), (rr, tt)), ((rr, tt), (rr, bb)),
        ((rr, bb), (ll, bb)), ((ll, bb), (ll, tt)),
    ]}
    if set(raw) != expected:
        raise ValueError("outline sides do not form the four closed rectangle edges")
    return tuple(MM(v) for v in (ll, tt, rr, bb))


def inspect(path):
    data = path.read_bytes()
    board = pcbnew.LoadBoard(str(path))
    if board is None:
        raise ValueError("KiCad did not load the board")
    rect = nominal_outline(board)
    f_by_reference = {}
    for f in board.GetFootprints():
        ref = f.GetReference()
        if ref not in TARGETS:
            continue
        if ref in f_by_reference:
            raise ValueError(f"{ref}: duplicate SMA reference")
        f_by_reference[ref] = f
    rows = []
    for ref in TARGETS:
        f = f_by_reference.get(ref)
        if f is None:
            raise ValueError(f"{ref}: missing recognized SMA reference")
        lands = [p for p in f.Pads() if p.GetNumber() == "1" and p.IsOnLayer(pcbnew.F_Cu)]
        if len(lands) != 1:
            raise ValueError(f"{ref}: expected a single front signal land")
        p = lands[0]
        if p.GetShape() != pcbnew.PAD_SHAPE_RECT or abs(p.GetOrientationDegrees() % 90) > 1e-4:
            raise ValueError(f"{ref}: signal land is not a supported orthogonal rectangle")
        land = corners(p.GetBoundingBox())
        covered = overlap(land, rect)
        full = area(land)
        inside = area(covered)
        if full <= 0:
            raise ValueError(f"{ref}: degenerate signal land")
        rows.append(dict(reference=ref, net=p.GetNetname(), land_bbox_mm=land,
                         nominal_area_mm2=round(full, 5),
                         area_inside_outline_mm2=round(inside, 5),
                         fraction_outside_outline=round(1 - inside / full, 6),
                         requires_edge_review=(full - inside) > 0.001))
    return dict(board_sha256=hashlib.sha256(data).hexdigest(), nominal_outline_bbox_mm=rect,
                scope="nominal signal land only; no paste, ground return, antenna, or fabricator sign-off",
                status="HOLD_EDGE_REVIEW" if any(v["requires_edge_review"] for v in rows) else "NO_SIGNAL_LAND_CLIPPING_FOUND",
                ports=rows)


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("board", type=pathlib.Path)
    ns = arg.parse_args()
    try:
        out = inspect(ns.board)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Cannot establish launch geometry: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2))
    return 1 if out["status"] == "HOLD_EDGE_REVIEW" else 0


if __name__ == "__main__":
    raise SystemExit(main())
