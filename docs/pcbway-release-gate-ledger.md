# PCBWay release gate ledger — Code-SDR V2 receive-only

**Status: HOLD / FAIL — no fabrication or assembly release.** Reviewed 2026-12-24/25 IST. This is a documentation-only assessment of the exact base below, not a change to KiCad project rules, layout, routing, exporter, or manufacturing package.

## Exact inputs and independent evidence

- Base commit: `07a7f6a3fb72279057793fa20ba948817ed3b6b6`
- PCB: `hardware/v2/Code-SDR-V2.kicad_pcb`, Git blob `074fac3dee4c917d3f8e32b532900c0365ff78e6` (unchanged through all diagnostics)
- Schematic: Git blob `986f3c3041ad65b2ed806ae146b0e53ca859f0af`; project: `7cbd72ad8677a937f15473708ff1048d0f943bac`.
- Standard diagnostic (isolated copy only): project `9388bdc5539dc9f76245232bb41e584b4675c3ee`, custom rules `914ca5d6b19517849d1fdb0c28b9c3d35ec613ce`.
- KiCad 10.0.8, saved-board (no zone refill), all track errors, all severities including exclusions, schematic parity enabled. Strict exit-code mode. Independent local library configuration uses the installed KiCad distribution tables.
- Original profile: 386 DRC warnings, 0 DRC errors, 0 opens, 0 parity. Original-profile ERC initial run had 331 missing-library warnings; this is not accepted as product evidence. Configured-library ERC below replaces that environmental result.
- The old July 2026 Ethernet-route ZIP contains an earlier PCB snapshot and DRC report, not current Gerber/CAM/assembly outputs. No exact-revision fabrication manifest exists at the documented final release location.

## PCBWay process facts, without pricing assumptions

The committed stackup drawing and PCB stackup specify four FR-4 layers, nominal 1.60 mm, 35 µm copper on all four layers, ENIG. This matches a possible PCBWay rigid prototype configuration, but is **not** a selected, approved PCBWay stackup or order. Solder mask colour, exact laminate/stackup ID, compensation, via fill/capping and special edge geometry approval are not confirmed. Do not infer standard-vs-advanced approval from existence of a generic service.

| Applicable or conditional requirement | Evidence and interpretation |
|---|---|
| Standard advertised trace/spacing | 0.10 mm each; the 0.15 mm price-saving suggestion is not imposed. Existing design-specific limits retained where stronger. |
| Standard manufacturing tolerance for 1 oz | Outer pad/trace to copper area 0.18 mm minimum; routed copper/profile 0.25 mm minimum; NPTH-to-copper 0.15 mm; via-to-copper 0.18 mm. These are distinct constraints, not a blanket 0.18 mm trace-to-trace rule. |
| Annular ring | Published 0.15 mm typical/minimum; 0.125 mm and 0.10 mm vias require explicit process-specific approval, not a waiver from this ledger. |
| Hole diameter | Capability headline 0.15–6.0 mm; tolerance page 0.20–6.3 mm. Headline audit uses 0.15–6.0, not a claim that a narrower specific process accepts it. Selected service/drill policy remains FAIL pending confirmation. |
| Legend | Published minimum 0.15 mm stroke, 0.8 mm height. No blanket override of artwork. |
| Copper-specific chart | The separately published 1 oz chart gives NORMAL outer 5/6 mil and inner 4/5 mil; MEDIUM outer 5/5 and inner 4/4. These process classes are not the universally advertised 0.10 mm prototype rule. The former uniform conservative NORMAL audit is separate, not binding on this unselected service. |
| Solder mask / assembly | Colour-dependent bridge capability and filled/capped via-in-pad process must be explicitly selected and validated in final CAM/PCBA package. |
| Impedance / stackup | PCBWay's rigid stackup catalog and impedance-approved production material selection are distinct. No selected fabricator-approved stackup, actual laminate or impedance evidence verified. |

Published sources (accessed 2026-12-24/25):
- [PCBWay standard and advanced capability tables](https://www.pcbway.com/capabilities.html)
- [PCBWay standard manufacturing tolerances](https://www.pcbway.com/pcb_prototype/PCB_Manufacturing_tolerances.html)
- [PCBWay 1oz/2oz/3oz trace and spacing ordering guide](https://www.pcbway.com/helpcenter/ordering_parameter_instruction/What_is_the_Min_Track_Spacing_for_1oz__2oz__3oz__Copper_weight_.html), [published copper-specific chart](https://pcbwayfile.s3.us-west-2.amazonaws.com/web/24/06/07/1427441892250t.png)
- [PCBWay annular-ring explanation](https://www.pcbway.com/pcb_prototype/Annular_rings.html)
- [PCBWay solder mask](https://www.pcbway.com/pcb_prototype/PCB_Solder_mask.html)
- [PCBWay rigid stackup catalog](https://www.pcbway.com/multi-layer-laminated-structure.html) and [custom/default stackup guidance](https://www.pcbway.com/pcb_prototype/_Stack_up_for_Prototypes.html)
- [PCBWay via-in-pad process](https://www.pcbway.com/blog/PCB_Basic_Information/Via_in_Pad_Design_PCB_Knowledge_177b607f.html)
- [KiCad native design-rule documentation](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html)

## Conditional Standard diagnostic results

No universal advanced NORMAL floors were applied. Existing board's 0.10 mm minimum trace/clearance and stronger net-specific constraints are preserved; the conditional standard profile enables five previously ignored categories (as warnings, not suppressed), checks published annular, outer-plane, hole and edge limits and makes former edge exceptions visible. No copper edits, zone refill or layout edits. **DRC exit 5: 620 findings (228 errors + 392 warnings), 0 opens, 7 parity warnings.** Configured ERC exit 5: 189 warnings, no errors. No generic trace-width/spacing findings under the headline 0.10 mm audit; actual process classification remains unresolved.

| Category | # | Disposition |
|---|---:|---|
| Via annular width | 199 | FAIL under published typical/minimum 0.15 mm: 192 measure 0.1250 mm; 7 measure 0.1000 mm. Actual conditional DFM deficits, not cosmetic. |
| Hole/copper clearance | 1 | FAIL: NPTH clearance 0.1407 mm versus 0.1500 mm minimum. |
| Board edge | 28 | FAIL: 25 edge-launch connector markers represent the deliberate footprint/mating geometry previously excepted by the local rule; not automatically defects, but no PCBWay exception approval. Three other copper-edge markers measure 0.2000 mm vs 0.2500 mm. |
| Via dangling | 116 | UNRESOLVED / FAIL release: possible purposeful single-layer or unused vias, but no per-marker proof of intended function/geometry. No blanket nonblocking classification. |
| Track dangling | 71 | UNRESOLVED / FAIL release: possible intentional stubs but no marker-specific proof; zero opens does not establish acceptability. |
| Footprint component type mismatch | 6 | UNRESOLVED / FAIL: native report expects through-hole, actual SMD metadata. Possible classification artifact but CAD/assembly population requires reconciliation per affected footprint. |
| Library footprint mismatch | 199 | UNRESOLVED / FAIL: potential installed library version drift, not established. The 199 findings persisted across four existing reports, including the library-configured comparison. No exact project-specific original library revision/hash manifest was identified; retain all findings pending documented provenance. Native report identifies footprint disagreement, not automatically a physical error; compare exact footprint pads/mechanical dimensions against controlled library and component data before considering any individual warning nonblocking. |
| Schematic parity footprint filters mismatch | 7 | UNRESOLVED / FAIL: potential intentional custom-footprint/metadata divergence; package and actual pin mapping need independent evidence, no blanket waiver. |
| ERC library symbol mismatch | 189 | UNRESOLVED / FAIL: 188 C_Small and one USB_B_Micro symbol library mismatches, not a connectivity proof; compare local symbol electrical pin definitions, especially USB. |
| Remaining five formerly ignored checks | 5 categories reviewed | Activated footprint-filters, footprint-type, missing-courtyard, NPTH-in-courtyard and PTH-in-courtyard checks. First two reported findings above; last three reported none under this run, not proof of complete physical assembly review. |

Prior uniform advanced NORMAL diagnostic was intentionally more conservative: 1,353 findings (961 errors + 392 warnings), 7 parity warnings, 0 opens. In particular, the elevated uniform clearance/width floors produced 499 clearance and 199 track-width findings. This earlier result must not be conflated with the conditional Standard count or asserted as a selected manufacturing service requirement.

## Release checklist

| Gate | Status | Evidence / limitation |
|---|---|---|
| Exact version/provenance | PASS | Git commit and PCB/project/schematic blob verified. |
| Open nets (native CAD only) | PASS | 0 unconnected items, both conditional diagnostics. |
| Advertised 0.10 mm generic track/spacing native checks | PASS (conditional) | No width/clearance findings at headline floor in conditional Standard audit; does not approve a specific process. |
| Selected service, stackup, drill/annular policy | FAIL | No order configuration or written process acceptance. |
| Required PCB DRC/parity, ERC | FAIL | Strict native checks nonzero, no waivers. Existing release exporter remains unchanged and strict. |
| Edge launches | FAIL | Intentional geometry candidates require documented manufacturer approval; no blanket exception. |
| USB/SKU, exact fitted BOM and lifecycle/sourcing | FAIL | No exact-revision comprehensive verification; USB symbol mismatch unresolved. |
| Digital timing, current and thermal reviews | FAIL | No comprehensive revision-bound evidence attached. |
| RF acceptance | FAIL | No independent complete revision-bound evidence available here; no new RF solver or tuning was performed. |
| Approved via-in-pad, mask, CAM and PCBA package consistency | FAIL | No confirmed special process or final same-revision Gerber, drill, placement, assembly, STEP, BOM and SHA256 manifest. |
| Ready for assembly/order/email | FAIL | Do not fabricate, assemble, order or send a release package. |

## Report hashes and marker register

The diagnostic receipts are not release artifacts, and only this Markdown ledger is eligible for commit. Raw-report SHA256 identifiers:
- `baseline-drc.json`: `3f79b37ab45cf4cc28619d22ddbf4da13e0c11484e5ceb4606b6b53f267d0e1d`
- `standard-drc.json`: `4019f6d1397bd715786b852c90ae911d2f56a2ad08c22e57fa5ad285c6fd95a1`
- `normal-drc-library-configured.json`: `1602ea0be057d8b700c0c4426e60fb90a36f2bd1ecf2d3bad8a21cf23fe90150`
- `normal-erc-library-configured.json`: `963e1b0f812003a31f7aaf4fc4010d73ee546f36100d4a60db6894733601e224`

Stable marker IDs below are truncated SHA256 of canonical compact UTF-8 JSON `[type,sorted([[item.uuid,item.pos.x,item.pos.y],...])]`; they deliberately exclude run time, severity and human-readable wording. UUID/coordinate mapping stays on the reviewed exact board; a later layout can require a new register. Duplicate hashes indicate indistinguishable item/type keys in the native report; repeated IDs are retained. These IDs are evidence indexes, not waivers. Every category below has the disposition in the table above. Reports carry the complete native descriptions and item references.

### schematic_parity / warning / footprint_filters_mismatch: 7 markers

`73ca3fc6cbb926ee` `8cfc726193a5287d` `93425243ce9f8453` `bcc3c325262c4fa9` `d931fe483a349172` `e87b2fdf67e55350` `eed0f9b89dc47745`  

### sheets / warning / lib_symbol_mismatch: 189 markers

`002a9e6ee3195ec4` `0156a42e33b6e0a5` `04131be9e88c1d0b` `04848937c796d3ca` `05aa7e52939875f2` `09fd1bd4cb5ac500` `0a9bb1f960b9c30b` `0b1e6b0f3e891c69`  
`0b2ed6bea7b1f3e4` `0dd9818919ad944f` `0f9e8a582c28351e` `10707acec43d17b4` `1087b20c3e4e2805` `14046970cdb3bbc5` `15add8d49287e5ac` `15b31e13d9bc143c`  
`16af7ca944278a2a` `172d15c451e94bb8` `1868f49398730f8a` `1a8eaf0de875d841` `1b482fdcce3be57b` `1cd4c775b8f0ee9f` `1ee06eb205f2ccaa` `1f2cfcf8c8729d99`  
`1f702f7a9bba936b` `2043d39341019a65` `225b67f8578597c8` `226238934a3f03f4` `22761968ffc71b79` `22c88463f6ad2e2a` `235f55cb7ebd61ab` `261d2238f216ddc1`  
`279826ec4665896c` `282b106199a45e33` `287963d5d28c8509` `295b9d8ae128eff5` `29917cbbf69d3bc0` `29b0a17a5b4511df` `29cd0fbc4ca6fc78` `2b1a5de156efb720`  
`2d111dde1f3edac1` `2d24f0e0bd2da37c` `2e1e3aea446c069c` `3152bcd2e873abae` `3187ca823f512712` `31d590d20675977e` `32b76dae6774cdb2` `32e51dd56fe11bc3`  
`361b53b92f3b6b8e` `3659a59725936b10` `38aa7d28e5d4525f` `3bb3b452cd5025ad` `3d7ba25bc1c8355f` `3ee7a937fdfeec32` `3f769987f2fcdbf0` `40830d122a49d7da`  
`435aa8d9dd42d8b4` `45076f85c35a4643` `462d19ad737a31c8` `49e88434bf1ae196` `4a15cb06a5fd0ecb` `4a9b2f85bb8d470f` `4d7ee2acf82c5cb2` `4e2659d64648f710`  
`4e55cd4404dcd4d1` `4fb646c4da973ada` `504e592a2abbcd4f` `525ad0e0541ac4d4` `53e76842de430f0b` `546b0547a7ff700c` `5867db6ad6e0cac0` `5913fe7b927b0bc0`  
`59afe4cd4aea8442` `59bc1757c116a9ed` `5a162973bb97cae5` `5b5457503e3292a5` `5f59c88d3a64efd4` `6153f7d2f0bf14b5` `635606e75217c218` `6458ec582ce1b4ff`  
`64593efaf733879d` `64bfbc6a40742a5c` `6790ae9d369bc7b0` `680ff0929cfe4b53` `68435ed345d14a3a` `699abef8742127d8` `6a866ec777b9bda7` `6b3968b448cf7410`  
`6b539be969995df7` `6c4c6dc92bbc7f85` `6cb8e28160d6e69b` `6d9063cc5f1360c4` `6dd36eaf12a6ec11` `6eb7d7bc03919dc9` `6f0f6e591c27befd` `6f9526686b33bf08`  
`70ed3f2e162ffc14` `71057acc5b345c89` `731dbafe960e061c` `734ec30e292f9cc8` `74a6b67c6b9d4e46` `77fed521748cb9c2` `787bb94c7e6c8ba4` `78a1cf137b87e8c6`  
`78be9f08d93e88d3` `79d34be9b6390d75` `83ab875d80123785` `83f6d958e33d847e` `856d750976ecdd83` `85b553b389fed391` `87076b1da40061f6` `87f433ce9bd01ce5`  
`88e7dae3dfffc3ac` `8af61de92e3825c9` `8b0e464c79bb67b9` `8b70455f9350c383` `98af7a80cd313d47` `98b8e2d65841c512` `9ac234c0e7edc934` `9b67151e772be1f4`  
`9c6d70ad3655ac1f` `9c8e07aee7f88008` `9d483311f02a69e3` `a1b327e9dd54c7cc` `a296a8889f6a876c` `a7032cac8bd38cc8` `a8300a755d71cc5b` `a8dc700358db8612`  
`a9275e4390ff1318` `ab0f48a8cff9ec1d` `abc31ef8b5259150` `ac944ef047cd7883` `ae12a7c578a5a16e` `b1dcbb68e888b451` `b41a8087aee5c419` `b443255f55367c23`  
`b45e0e8ac786a2f9` `b7cb90d9ddedc4fe` `b8e10f1b73a8bdf2` `b9a13bb81915cdfb` `ba981ad26853313d` `bce978d522bd53f6` `bd2922bce7691794` `bdadf5b5f7e7acb4`  
`c1bd6c55bf7085ab` `c25ce23ce06c1d91` `c4353e80008949c2` `c507041272a16ce3` `c572300a70fd7bec` `c87029461de3a5d2` `ce408ff514ac2d28` `ce790d0d7eab08ea`  
`cec299dd55f9689b` `cee2b66c7f771db7` `d06041be713bcb22` `d0e5b88f72be7270` `d23a7c7cc45bf3d0` `d32c926de681cbe7` `d49d6b95f5481f50` `d4d49d0c11b31c66`  
`d5cc371d81e02c7d` `d70e48a483e4f131` `d91337d7b0727963` `d920ea4eb4487a02` `da13cecf428c12c9` `da9f36785d9a2157` `da9f9808455d57c1` `daa31661180e62b3`  
`de67cdabb075db87` `e06c718e9e7ae896` `e08917bf8bd3607b` `e15e4d2ca36acaf6` `e3f951bf1c3eab55` `e58ee6d823d8be11` `e81f1d4d9cad86f4` `e9565f7d75f7b1ea`  
`eb1d4053e8f4775e` `eb674620e3f43041` `ecbafcc6f299954e` `ef9fc9d45ec1deaf` `f087e3d6380fcbf5` `f10e9dd41f585c0b` `f1cbbadaf6caa497` `f5529c2a1ce2c35f`  
`f822f591d9ff5090` `fc744f8beedc403a` `fdb83782e55c95ce` `ff3fc5ea61f29d3a` `ff70dd6d7f599707`  

### violations / error / annular_width: 199 markers

`0040b9f9312b0832` `014f08c4e659d091` `049971b552ab0860` `050c79c3880ed8f2` `05772157b49be8b7` `072e5e3dee3ff683` `087473e310543d34` `0b369c109fddd935`  
`0c10fd946c35d38e` `0c7c7df32f10c2fa` `0c89ee8823cccf3a` `0f4cff9ae520cbd5` `0ffa0c4806c03cc7` `0ffca6c1d1cb0ea3` `105655508fee364e` `149cfde08292b89c`  
`15cbe78def3acdd5` `16d6e754799a8590` `177dac52b5b7bf86` `17f453cb62f7cb29` `19575dd97551526f` `199472f94ab0ff64` `1a0bf02f9a46deab` `1a525f019481ecd5`  
`1c58581a4682fe89` `1cd19da9e2b2ff1e` `1d543c49a004d352` `1f4b8504ca02618f` `20617f100fc7f4d7` `2146e27fcc2842ed` `21b46b7210ca9d1e` `21c946ac339fc75f`  
`21ec34e0faf86c74` `228fc1589db6faa9` `22cd1ba67eea9671` `2656525e2441a320` `27d9940507f03a17` `2968afc5d706c428` `29d7d30a3ef79a53` `2b7129e20651cde2`  
`2bf4c724e9bc2a8e` `2f01be12bf0ddab5` `3032ffae0b2716a5` `3353bdfd8ada5b4c` `3466b2d56999ff8d` `34d80d518e9c81af` `35cb9d351c8b3d2c` `36c263514f47d7a7`  
`3958750fdc42af86` `398b44df259efbb6` `3a49fa02a5bec7d2` `3a4fed949836e1b1` `3f1acea32eae9c29` `40be5a3790cd2dbf` `41494d87a8c1522c` `415a97a7b0ee339b`  
`45d2d3ee049acc0c` `471ad4452e3b1881` `491e902a291bb5fd` `4acb489ab8527338` `4b802a24b33d0f37` `4c4e0b6a8177fd8d` `4d84d397db0c18b6` `4fdf6acfc38425b0`  
`5077a57477ba28bb` `53d73ed09a249e52` `544088cb34ad7795` `54482f86f71ec69e` `545cfdd81b58c81a` `56a2b78404d02050` `56e5a22d1ab22bf0` `5808186048de7595`  
`59d65368d100daf6` `5b683977f1051bad` `5b8730af16eb9bca` `5b9c4a78fe6f9e10` `5e3219cb01d965c2` `5e5faac376966d3b` `5ea6fd1d2c3087e5` `5f4203a8fade38fc`  
`5f53beb1b15ce713` `632ca3b63c43862b` `6345680e02a654fd` `646b83cdcc64b64a` `646e0979c33ea637` `65b8a3c4c49d88ca` `65c5e7d277ba92bd` `6695792b0bc551d9`  
`6a08d0948bdfcdd4` `6bd99bde90144ddb` `6e256e5abcded83a` `6efe356fedd1ac5a` `6ff83a6b90abd52a` `7071b06ef24617c7` `70ddae2a5a82ee72` `71bf42a37914a55f`  
`72bc7e84b3c559e7` `72f7970897c80c04` `78fdb095002602d8` `79039b15a1f6e8e8` `79460c52c65ace01` `797c70642edc2350` `7c67b06822066618` `7d37d970e6ae5fc6`  
`7e69cb0cf8bf37df` `7f426b2eef7e6528` `814e2739833b7117` `822a45f23333780c` `834d6e860ee724a7` `840686e045fa4a4f` `85612534962213e5` `871e842b3e3d4b2d`  
`8930dbda3886de18` `90368dd77d29a212` `9087502a0253fcac` `910f709794049711` `917e8d3406b8f5b4` `925ae3e28fcb41bf` `96d3086c44d72387` `9b312151425f2901`  
`9c8fc3d3b18bffd9` `9d144802beadf9b0` `9e13fdf37ae89059` `9f2a3a2a4acf01ef` `a00192ed4d7b8011` `a1f42424973de168` `a51e4750e10f48a5` `a5a19dd24195af6f`  
`a5a23caf485c63fd` `a5a744faff8ebd8d` `a6c73b843bb3cd3b` `a9d6dbeaa8a4bcf2` `aa7b1ae52aab01e1` `ac45079befd82d69` `ae86229b457d4261` `b09e336750553363`  
`b3e6551fde424699` `b4e4933e3447a05c` `b5fad3da0b19bc8c` `b64ff85412eb103a` `b6c3c026864197f5` `b7ddb0c9e5609656` `b7df984df3b963ab` `b865c94fd4ec9085`  
`b87548c1d9238c15` `b9677bc52027e5fa` `bbf236eeb024ebf2` `be0e8f18c8f8591a` `bfef4ab18c7a053d` `c09dc9a29a0b2eba` `c392e9d9fce940ac` `c54912bfe582ac83`  
`c843a0234b9c652e` `cdb28c257638e9e8` `cea119c3034a6a6b` `cea59210a987bd4b` `cf0480231a95d618` `cf9dca19fbb2f01d` `d0d8ac1056d78a34` `d1829da3d08432f6`  
`d26edb59f4057d08` `d3ff77cf72605b8e` `db1c97c810d8130a` `dbdb48ed8cb0801b` `dc1f40e5267e773b` `dd5c70bf278f749a` `dea4a8253dd8782a` `dfc7b98c26e868ba`  
`e24a8b6084d4f791` `e29656898deefc77` `e4654a343eefd87d` `e4f47ea6269d2083` `e60bb067fbdd41f1` `e6788b3fe19d0331` `e7b6040963f82b06` `e7b8bc1712d7b685`  
`e86bf8d3da71f93b` `e904aa06f1c2a8bd` `eb26694964dcb5b3` `ed60c1571da995e4` `ed655c2167dee26e` `ed82655061155558` `ee47c68a95f307a3` `f1a8d5860e674317`  
`f29eacb1536e44d4` `f61009327fce326e` `f786c80ff74bd22c` `f87667486523914a` `facbacee33d5a599` `fb85c5a8869c7427` `fbf9211266bab207` `fc163bcaff3316b7`  
`fc195ce63f085ed7` `fcdd65ea09702c22` `fd11659e42cb653e` `feabad267e8d72d4` `ff0ba75db14c6bba` `ff66dc525f0f4ef6` `fffb1ee1b38b678e`  

### violations / error / copper_edge_clearance: 28 markers

`05ba2a5b4a41d322` `071edb52c490669c` `0aca2c6382fac791` `19098b6434cca98c` `24415ff4b1baff3e` `2b4fbee2062192c8` `2d30fbcb09c9736d` `2fd69a0120057c19`  
`41a585ab36aa887d` `51f3b09bc84ae626` `5859091f7d98141b` `7b1b5bf1446bc786` `8043ae0836ad4b0a` `8291536445f74962` `830c75ce735dfbfc` `8d30c9b26c06d7b9`  
`913f5274c27382ab` `952a4c165f66213e` `9e96666631c5c62f` `9f5a83ea14fa0be7` `a7c7414fc95d59ac` `b56af2c29f21d2fb` `c6d68982811f19ba` `ca4adb2f3ff1f1c0`  
`cf7757e9b8168d43` `cfeec4bc47995390` `d7d4feab4e0c8a33` `ecf39a77409780ea`  

### violations / error / hole_clearance: 1 markers

`bf15acd195aa5796`  

### violations / warning / footprint_type_mismatch: 6 markers

`01ee9bb1461478a1` `2ba8d0f9c290e2bb` `76a7d3d794128c1c` `9e15c81537ac46b0` `9f53fe85ebeec31e` `f93baac9f67647dc`  

### violations / warning / lib_footprint_mismatch: 199 markers

`003d5ea42815dac6` `01221bce98f31437` `030d8b18ca49e51a` `037314465d9eb2a5` `03893dd01f1b74d7` `038c0f6aad45fdbb` `039639b12ceddefc` `048e7118c282c078`  
`06cd0b871ea3df6a` `08db17bcd9bddc4d` `0a0a18d455c176cc` `0b0b903a4be1e2c4` `0b157b527a3148bc` `0b1c6cfef2275ac5` `0b998bf02d12544c` `0dbce7d085159961`  
`0decf4554cfedfe2` `0e3f78cece2ef275` `11b9ffa0ea44d99b` `12e16b523b408c6d` `17056e20c218475e` `17cc6125a247b342` `1804e040b6f065bc` `19bb0e7d970fa1db`  
`1c8856ce57b50d1c` `1f42641d0ab39030` `203a33d156ab3bb1` `25886f3fcf368cec` `25dbfbab4e563103` `270a70342f1bcf3f` `29d2e828fa6920a6` `2ae2e35ec1685056`  
`2b5b99ea29f921c6` `2b8beea0a8173657` `2cb9cb635994acc3` `334896dabc515428` `33bf345ba3429aa1` `33c1f067f4de5c9c` `3522fc323dceab00` `3582e67fbbbd0ad1`  
`35cce52285362efd` `35d84d21dce3ad1e` `37a98608b540c2d8` `37bce01a01aa8d71` `39670b80a23136ce` `39b29833631be77d` `3ac7b865813f86c4` `3e0c1624218b4944`  
`3e59d8db18d7f1ce` `3e8b7bf28380b34e` `3eba62f69f5cb254` `41e9ce814c2b2059` `4391f71a1273963e` `4512708b2a6e3d67` `45c8d6f30d15df6b` `4611b1edf7ba2b16`  
`46d39cb686e394ea` `4753cfb5a2c09a3d` `48aa8c98fdb03d08` `49f9d7f0741e0f1b` `4acf312027f0955b` `4ea6db23ab4e77f9` `50977711549a3b5a` `50be952eb51d6ee2`  
`55246af3b6c328a4` `559a4f1a8200f430` `56f6eefe0a2b993f` `570d413dc1e047ee` `570f8e0da77e0dd9` `58bfba2965fdc977` `5936e111e865b98d` `59cd1897160c7d1a`  
`5c243df01c751a8e` `5fdfd14db7a3a22e` `607dea4c36a954cf` `6122011daf74f9b7` `614b5dca67d21ad9` `6231037a57394f65` `62368e3c91f185ec` `6250851ebf2e912a`  
`636b3f03e84fe229` `661103e135e34bdd` `6693400fd958c622` `698564348b5e26c6` `6b45238f42a68908` `6c04e7aae5e8861d` `6f0b1e4bfa415b9e` `703c718a1aa49843`  
`7064cf3c914622eb` `73ba2f841c5dab5b` `73c76fbae1267fd4` `76c14860cb3be709` `779a9664310b82bd` `7a611674f1f35565` `7a6b65a23e46f990` `7add6b9afdd51bbb`  
`7babe730e3f34b4c` `7f95524a3f468ce8` `81087f22605abafb` `8159b3372527ff8c` `8271f405a590c073` `847824fbc11957b9` `84cf2d8a9130fe00` `86855a5e83a83349`  
`86d1da5d41eab79f` `897c62db1e070330` `89b3b068a51fad9c` `89e147d48207fbf0` `8a14616be1bc6c10` `8a192e8b64727baa` `8c3d6e870322edfb` `8f500f4f94bd475c`  
`910dd6b0d62bb3df` `916d7179d82a1636` `920569d230ad1b07` `92a1a77aa1bb2dea` `936e4de313a1dd5a` `9521b3c71474b273` `9609bcc2e02b43d9` `961e70feda9b4d92`  
`96cfa3b1b98f61cd` `97cd4cf5226353e0` `994df3a9e72079de` `9e9964ea6f43ce31` `9fe592687511ca99` `a0646671ff7f9e7d` `a2ac69093c9676c4` `a5e1736e2c46b38b`  
`a8c891b94a019476` `a9449e6fe9a0eeef` `aaf860081cd09282` `ac2165fcaf8a01fe` `ac582cb62908a095` `ae875d868b071edf` `aea9da4d0b0e61f2` `aeb33243a1a7da41`  
`b10afd8776297862` `b3ced71ec2dcc049` `b5177cc14ec6c953` `b544ef17c1f11ddc` `b704c673ecd773d8` `b8e70c18e6ca6769` `b9e9d27854292e49` `bc560e51ebf8ad2c`  
`bd77b49dc70d6bbb` `be45f37253e4ea3b` `bf5d22191f09efc2` `c03fe7d18176df18` `c042d1d59712dd98` `c138b01423158a77` `c1c319030f463cd3` `c402170232f9b9f3`  
`c4b8629962210ae6` `c67b751f26be5a93` `c7b7105cfa8bfca8` `c8235c21192a858b` `c93c2631c7d7d0db` `c99d07c151976ed2` `ca513c2148c277d8` `cf9c3fa946fae814`  
`cfc4c4ca33abe89d` `d1259a3c3bb85d61` `d487244a1550cf60` `d5b316d435d8c670` `d84aa3822f4c2b74` `d96583fd7f2b840c` `da4881df64411242` `da801e17bdc0f499`  
`db06353e87c8309a` `db3404c587f00c4b` `db5573720aa33965` `dd2a5085edb53425` `dea71244ea9fd649` `dfce9b42f28c1730` `e03aded8e1129d57` `e308cd16e8b5d98c`  
`e3f198d644553ddd` `e3f945feb8d7935a` `e41f2d4078773ceb` `e61b16831aaf2411` `e6c8f8f69d24b8f3` `e9328fb06de2dbc2` `ea0ef08cde83cadf` `ec0b88a58b5be4a6`  
`eed4bc38c11eeac1` `f0025e847fef1f8f` `f2afc727bd93ecb1` `f4b08f9911c50bf0` `f6281ec0777255fa` `f653d20d1ada7f2a` `f80b512c84f4be2f` `f814666d59236143`  
`f842def8f52aa3b4` `f985ddd4f36a8774` `fbad7828208e656c` `fca7159a0655ceb0` `fccec292132899f1` `feaa606ae48e54ac` `ffd8c952947ef155`  

### violations / warning / track_dangling: 71 markers

`0131ecb4ef333218` `01fb452422486c59` `04ced13925178b47` `06ce5efa86c21b30` `0717ab4f85be0a29` `07837678bfcf7b72` `08560e875508aa5d` `0cae723c68a72db4`  
`0d097b1f8a7ac9e2` `118f643931a9d336` `130a9d248e3b033c` `1b00772e84a5e71b` `1c2052213eef73b5` `1e12affd4d5bf858` `1febce96d7f444b6` `2318593208c876de`  
`2502795667ca8c90` `2795ff0bca2f36d1` `2a04169d4b12efb1` `3244a0e8a96e8343` `334fadeb1b1be2e1` `3d87d926f2805cfb` `3ebb8c47f0cba39a` `400058f75b227d11`  
`446bdd035ee8f27c` `47c3f0a5ba73fb4a` `58cfd0acdcb27e33` `59bf859ad30006d9` `5def662e5ee4bcdc` `5e8b6aa55de50d9c` `60f2e0f493ecbd46` `61147c1216103695`  
`648139c675349a15` `6595fb8d1186ac65` `66d7e177ef88c544` `6a1f03a525d1b2d4` `6ca28492c7e0d2f8` `6eb1561b6e357200` `6f2fa439b461d9a7` `762a22ee98815f3b`  
`778d88d045a742d5` `7e309dca1b441b31` `8c91ace315b5d2a0` `90d62acc98d9d36d` `9158f336b93ed0e2` `934b5c759fd05f0b` `957f0f695426f83b` `977cf9141495d4d4`  
`979d86cb6218ae1f` `9c7c652a3dca165d` `9e5afcf21ab720c9` `a39c9076df49110b` `a6afc9237de8704f` `aff52990a9d04174` `b13528076388622a` `b94211ca1b640992`  
`c19dbee3fcb20684` `cbb5884aeb8a3b78` `d454609ca31a67e6` `d99875ca4ac80af1` `dca9e47fa5db6439` `e3b9d63da9dd72b8` `e8e6ff938943c04b` `ec49c472a70a3891`  
`f57b45edf5234751` `f6d13e946e852a48` `fc0f246951808715` `fc740debbdff4aee` `fced714904bea0c8` `fe73bfbe851dabe1` `ffc588617bbdddc5`  

### violations / warning / via_dangling: 116 markers

`0045981db9435d51` `00988b7dfe21a6ad` `033862f91b604d32` `05da45faf539514f` `092fede8fe552ce4` `09cf5cbf399ade2a` `10a9cdb4393509a4` `1171a26aa83470a1`  
`12d48d9dc23b115b` `13c2f3641d0d9a19` `17f937f918d4edcd` `1f5dd3fef7cf4350` `1f5f0d42bb6cc601` `1ff6a75ebfcb4a3c` `2271e5861bd13a72` `237a56d335026a27`  
`274795c194dd43e4` `278d663891b06819` `282cd2bd9b312f20` `2bae030cc0199477` `2d575d4d2ed550f5` `32cfe5bd49a594ae` `34f5c5aab073b29b` `362874528b9869ae`  
`369e519206aa95f5` `395ec9be9dc277c6` `3cdfc27b7882e1c6` `3d6e1c74b8b1a4db` `4121b0214f42b806` `4c7e1d3409df9ff0` `5315576f5357dad1` `535c8013335898fe`  
`53ea1a59adc7b220` `53eb5e3cbdd15564` `543dce68912c8270` `5d8ac93d48970289` `5e58d3b6777c5a84` `60d53e176e85f1d2` `62336fba11e4841d` `650c12de50b44efb`  
`657d13b7ea3e850a` `68eeaee91baec0c3` `6a661660dd46b909` `6b976464f01126f3` `6c3310010390eb46` `6fad80e8f14d720d` `70e062476c5719d9` `71475d418f987d0f`  
`7330458ad6d5b1f7` `74499a11e199c174` `7a95e986bc6056fb` `7df012ff02dce126` `82e6fc69fa0f3df3` `8631670ce79cb5ea` `869ae09e00c249cd` `8cb7b9d325f5f690`  
`903f7801c51c51a4` `947d22cf63e659a6` `96bf65b963bf9167` `9a92d4c4925e4286` `9b1a3103b8d46078` `9da20d84880296a4` `9f33c65d0e193e60` `a0d76853e5f94176`  
`a13c94f8edac987e` `a145465d1e02b8c2` `a5551fd1ef43fabe` `a79a6ddec4be3324` `a7e7de69be62a41f` `abdd4bf43a1cd312` `ad9d3e4fe46a36f6` `aeee6b7655d944e1`  
`b1bcd8cac9e8a83d` `b39de01cd62a4ffb` `b493bbc6eb9e2623` `b69ff218bce850f3` `b7b4726c0098ca17` `b7fd792b5f72d114` `b83b911647a48246` `b9a1ef64e1f63243`  
`bad4ec4a5afefacb` `be112fe0f4bd46c9` `c015e69ed74c2916` `c3f4b88ef5db4e71` `c5e6b8e411da5510` `c647f6ed23b8aa9a` `c64a96f6934f77b5` `c66e32897a22a88b`  
`c8bfaed64ec3a1a3` `c93d3f28ea346a63` `cd0abe223e890fb3` `cd8704bd64af4af8` `ce722494ac84681c` `cec5904e3381a0ae` `cf33270ef8d9116d` `d2658bd7c221667e`  
`d34360d0f91d4a6a` `d5601001691fed5f` `d9cd1a941926080a` `daee8cd5be2307b5` `de29d7204a6d3b2b` `e23ffd39990e9097` `e281143fbffab157` `e3e2aa37d7b7aeaf`  
`e4d72cbdfa8e1b36` `e5a37d46482ab09c` `e67470e0aa0918dd` `e6db3ac6147b6711` `ed29ce56d01f2082` `ed9c0fba91e6737d` `f04bfa16db1ed74c` `f5be8131d6bb8ebb`  
`f83291eac95a02ce` `f950e180b3186f68` `fa078f6d6659f779` `fbde77e744b477f7`  
