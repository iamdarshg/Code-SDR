# Assembly review only — do not place an order

Source: Code-SDR V2 PR #71, commit `3bc2d383948723b0ca256ce39eadacb919fcb6d0`, board SHA-256 `ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150`. KiCad 10.0.8 hierarchical XML netlist and native position export are the reference. The source package, design and copper are untouched.

- PCB and schematic carry the same 373 designators and identical footprint names. R153/R156 are DNP in both; the original position file lists them anyway. These two, and only these two, were removed by native `--exclude-dnp`. All remaining 371 position rows match package geometry and orientation within its four-decimal output precision.
- The review placement file has 368 SMD/hybrid rows. The three wholly THT parts remain in the BOM, but do not need pick-and-place coordinates.
- The review BOM has 371 populated references. Its author-specified MPN fields are kept where explicit. Generic passive lines, catalog suffixes, special compatibility constraints, and unselected exact parts are labeled for review; no alternate MPNs were invented. Resolve the review flags, verify the vendor's rotation/pin-one convention, and regenerate against the final board hash.
- Follow [PCBWay file requirements](https://www.pcbway.com/assembly-file-requirements.html) and [PCBWay assembly ordering guide](https://www.pcbway.com/smt_ordering_guide.html). PCBWay-supplied first; Mouser only if the exact substitute and assembly acceptance are confirmed independently.

This is a reconciliation candidate, not a manufacturing release. RF return paths, endpoint skew, and exact schematic parity remain separate gates. Do not combine these CSVs with an older package.

## RF launch purchase hold

J50 and J60–J63 name the exact intended Molex 73251-1153 in the footprint. That identity is now explicit in the BOM, not approved to order. The [exact customer drawing](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/732/73251/732511153_sd.pdf) gives a DC–6 GHz electrical range, while the [exact product page](https://www.molex.com/en-us/products/part-detail/732511153) lists 18 GHz. The drawing’s own referenced [Molex SMA family specification, §1](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/productspecificationpdf/896/89675/PS-89675-346-001.pdf#page=1) is for the interface and gives governing precedence to the part-specific sales drawing. Treat DC–6 GHz as the documented limit unless Molex supersedes SD-73251-115 B3 for this exact part. The currently selected part is therefore out of specification at the upper endpoints of J61 (6.8 GHz), J62 (9.2 GHz) and J63 (10 GHz). J50/J60 remain held for the physical launch and assembly fit, not the upper-frequency rating.

An evaluation lead for J61–J63 is the [Cinch 142-0751-871 surface-mount launch](https://www.cinch.com/products/rf-microwave/connectors/142-0751-871). Its [customer drawing](https://www.cinch.com/media/drawings/products/rf-microwave/connectors/dr-ccs-john-142-0751-871.pdf) supports DC–18 GHz and uses a different pad pattern. It is not a drop-in: compare its edge datum, terminals, enclosure and actual PCBWay stack before rerouting. Do not substitute or buy on this review.

On the exact 101.6 mm board, the signal-land centers of J50/J60/J62/J63 lie 1.72 mm outside the nominal outline; their inside copper reach is only 0.82 mm. J61 is placed differently and its land straddles the nominal edge. Copperline's outside-terminal warnings reflect the authored geometry, not a smaller board bounding box. Confirm the footprint's board-edge datum, remaining copper after routing the edge, solder land and paste coverage against the vendor drawing and actual board edge. No blind rotation, footprint swap or routing workaround.

## Power-device identities and assembly classification

U1–U9 now carry the exact Texas Instruments catalog MPN and package verified against the #71 schematic and PCB footprint. These are part-identity checks, not PCBWay availability or rail qualification. Nine IC packages with PCB thermal vias are SMD assembly parts, not hybrid parts: the drilled features belong to the exposed-pad land pattern, not protruding leads. That corrects BOM classification without changing either position or clearance. The RF launch holds above remain in force.
