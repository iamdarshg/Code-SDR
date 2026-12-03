#!/usr/bin/env python3
"""Generate an unrated LO_LOW ground-reference experiment from the exact PR #71 board.

Use KiCad 10.0.8 system Python with pcbnew. Keep the output in a temporary
copy of the V2 project, with the original board basename so DRC loads .kicad_pro
and .kicad_dru. Do not use this file as a Gerber/fab preparation script.
"""
import argparse
import hashlib
from pathlib import Path

import pcbnew as p

SOURCE = "ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150"
POLYGON_MM = (
    (23.40, 30.70), (25.88, 30.70), (25.88, 63.80),
    (23.05, 63.80), (23.05, 61.22), (23.40, 60.80),
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.source.resolve() == args.output.resolve() or args.output.exists():
        parser.error("output must be a new file, not the source")
    if digest(args.source) != SOURCE:
        parser.error("input is not the verified #71 3bc2d383 board")
    board = p.LoadBoard(str(args.source))
    zone = p.ZONE(board)
    zone.SetLayer(p.In2_Cu)
    zone.SetNetCode(board.FindNet("GND").GetNetCode())
    zone.SetAssignedPriority(3)
    zone.SetPadConnection(p.ZONE_CONNECTION_FULL)
    zone.SetMinThickness(p.FromMM(0.15))
    zone.SetLocalClearance(p.FromMM(0.20))
    zone.SetIslandRemovalMode(p.ISLAND_REMOVAL_MODE_ALWAYS)
    outline = zone.Outline()
    outline.NewOutline()
    for x_mm, y_mm in POLYGON_MM:
        outline.Append(p.FromMM(x_mm), p.FromMM(y_mm))
    board.Add(zone)
    board.BuildConnectivity()
    p.ZONE_FILLER(board).Fill(board.Zones())
    p.SaveBoard(str(args.output), board)
    print("source sha256:", SOURCE)
    print("output sha256:", digest(args.output))


if __name__ == "__main__":
    main()
