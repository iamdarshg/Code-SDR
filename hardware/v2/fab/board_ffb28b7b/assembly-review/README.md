# Assembly review only — do not place an order

Source: Code-SDR V2 PR #71, commit `3bc2d383948723b0ca256ce39eadacb919fcb6d0`, board SHA-256 `ffb28b7b912e77b0107ced50eed04e60f3d6088302d6970592a4662a4e694150`. KiCad 10.0.8 hierarchical XML netlist and native position export are the reference. The source package, design and copper are untouched.

- PCB and schematic carry the same 373 designators and identical footprint names. R153/R156 are DNP in both; the original position file lists them anyway. These two, and only these two, were removed by native `--exclude-dnp`. All remaining 371 position rows match package geometry and orientation within its four-decimal output precision.
- The review placement file has 368 SMD/hybrid rows. The three wholly THT parts remain in the BOM, but do not need pick-and-place coordinates.
- The review BOM has 371 populated references. Its author-specified MPN fields are kept where explicit. Generic passive lines, catalog suffixes, special compatibility constraints, and unselected exact parts are labeled for review; no alternate MPNs were invented. Resolve the review flags, verify the vendor's rotation/pin-one convention, and regenerate against the final board hash.
- Follow [PCBWay file requirements](https://www.pcbway.com/assembly-file-requirements.html) and [PCBWay assembly ordering guide](https://www.pcbway.com/smt_ordering_guide.html). PCBWay-supplied first; Mouser only if the exact substitute and assembly acceptance are confirmed independently.

This is a reconciliation candidate, not a manufacturing release. RF return paths, endpoint skew, and exact schematic parity remain separate gates. Do not combine these CSVs with an older package.
