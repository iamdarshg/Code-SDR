# Passive footprint reference review — 2026-12-25

**Status: REVIEW ONLY.** No DRC exclusions, assembly waiver, design change, fabrication approval, or manufacturing readiness is granted by this record.

Board: `hardware/v2/Code-SDR-V2.kicad_pcb` at Git blob `074fac3dee4c917d3f8e32b532900c0365ff78e6` and SHA-256 `058fd24ad558e93d438e70b2bc1883ed064f107a96680be90c87efb6aeb856aa`. KiCad 10.0.8 native diagnostic report SHA-256: `c2b3e8f678834d3f1c0133bc4b9aae6bc0c730118f167dea22187d13caa60f15`.

Of 199 library footprint mismatch markers, 167 stock-passive references were compared. For 160, the native comparator on a temporary library copy attributed the mismatch to body-silkscreen graphic differences; the original board and library were unchanged. Seven tested passive entries remain unresolved; the other 32 markers were outside this comparison. The 160 references were independently verified as unique in the board file. None has a visible printed reference label; all 160 have fabrication-layer reference fields. This is reference-text provenance, not an assembly-document check.

The existing V2 assembly drawing, BOM and placement file were not identified by the targeted repository file-name inspection. Consequently the evidence needed to resolve assembly-label consistency is missing. Mark all 199 warnings as open pending appropriate review. PCBWay's general [SMT guide](https://www.pcbway.com/smt_ordering_guide.html) and [assembly-file requirements](https://www.pcbway.com/helpcenter/pcb_assembly_ordering/What_files_are_requested_for_assembly_production_.html) do not certify this board.

Evidence identifiers:
- Comparator report SHA-256: `3a73b157ed9bee74a2cb61013ac86c783a7e94b9c0b3014f8c8e6e07bbf637dc`.
- Read-only reference identity audit SHA-256: `a93c9fedb8b95f78d1054637f28a0b8872dc0f0dbb735a2dae8d503448884637`.
- Independent parser repeated the reference counts: 160 rows, 160 distinct references, 160 unique board instances, 0 visible printed references, 160 fabrication reference fields.

## Reviewed warning identities

`EXPLAINED / OPEN` means the observed comparator difference is explained, not waived or accepted. `UNRESOLVED / OPEN` means the comparison did not explain the mismatch. All rows stay open.

| Reference | Marker UUID | Review state |
|---|---|---|
| C1 | `00859728-9ded-43f1-a4d0-6e8305ddec73` | EXPLAINED / OPEN |
| C205 | `02584b6b-de8e-4fef-9a97-0e0fb1a5d373` | EXPLAINED / OPEN |
| C78 | `02a624b5-65c0-4a8d-819a-4ee6448453cc` | EXPLAINED / OPEN |
| C60 | `0587cd25-bfb2-41aa-b498-903939fc1543` | EXPLAINED / OPEN |
| L91 | `07fa1642-ddd8-4088-b66d-8b72653c67ae` | EXPLAINED / OPEN |
| C226 | `08b47ef2-23b1-4c88-830c-39ca836c7353` | EXPLAINED / OPEN |
| R132 | `08ba7c1e-945f-44ab-be3a-211554744e4f` | EXPLAINED / OPEN |
| C256 | `09b8e45d-e16d-40c3-a160-6e145ae85cc4` | EXPLAINED / OPEN |
| C247 | `0cfc1921-7f14-4199-a541-aeae45333ab4` | EXPLAINED / OPEN |
| C284 | `0e3fb55a-4883-48ea-a27e-7acc3d3585df` | EXPLAINED / OPEN |
| C4 | `0ed8070f-ddc9-41b0-8e66-1cb5c6c8698e` | EXPLAINED / OPEN |
| C264 | `0edf42d1-5cad-40f2-8e11-252fe2a58899` | EXPLAINED / OPEN |
| C71 | `0f2d1d78-c3d4-4a8c-a067-8086abda62d3` | EXPLAINED / OPEN |
| C293 | `10460201-f297-4995-bf1c-4a409c156dc5` | EXPLAINED / OPEN |
| C255 | `1162d18e-e2db-42ee-b23a-670b256fcaf2` | EXPLAINED / OPEN |
| C3 | `12bac2c7-b2bf-4fa7-b83f-8c6e8386ca0f` | EXPLAINED / OPEN |
| C272 | `13c57335-62e6-4502-8f23-101ee2386f86` | EXPLAINED / OPEN |
| R73 | `13c680bf-8f2c-4c0b-ad09-e5f2e38942ae` | EXPLAINED / OPEN |
| R71 | `1517aee7-74ed-4898-b474-e3053bdf3c5d` | EXPLAINED / OPEN |
| C20 | `16c6461a-7693-455a-a1cb-f81acd19b46c` | EXPLAINED / OPEN |
| C62 | `16d2c2fe-d333-4a80-864c-8a22e8493b62` | EXPLAINED / OPEN |
| L85 | `16e79f42-220f-4272-9583-ad0f14e9cd8d` | EXPLAINED / OPEN |
| R91 | `170f749a-27d9-417b-8a51-d9393be077b5` | EXPLAINED / OPEN |
| C262 | `178a042a-a704-4f64-99e9-bf43bf5fc125` | EXPLAINED / OPEN |
| C281 | `1851a666-24f9-4005-aaef-99c84e839ecf` | EXPLAINED / OPEN |
| C342 | `1cf686e7-2b3e-4f33-8901-101790abd917` | EXPLAINED / OPEN |
| C308 | `1d745d4d-9b8e-4beb-95ab-17e31aa08a7c` | EXPLAINED / OPEN |
| C72 | `1ed8ceea-ce2c-4349-b6b9-f73c2bddc254` | EXPLAINED / OPEN |
| R40 | `1eecf360-4126-4307-bb9e-616fc8353bd1` | EXPLAINED / OPEN |
| R95 | `1fa67695-2302-4225-8f02-67e7d2c9d10c` | EXPLAINED / OPEN |
| C278 | `22052af4-8788-445f-a743-cc39d3702cca` | EXPLAINED / OPEN |
| C273 | `22dffa3c-028b-4c88-80cc-54b6a47ce727` | EXPLAINED / OPEN |
| C5 | `231957f5-c16b-4b02-aa03-d42f3aa0bdc9` | EXPLAINED / OPEN |
| R90 | `28b50a3a-8d9a-46f3-a4b7-c8d9237655cc` | EXPLAINED / OPEN |
| L80 | `2916cd4a-a28a-426a-aec1-72235f853e5d` | EXPLAINED / OPEN |
| R41 | `2cee77c8-5bc9-473e-89c3-06f07a1b477d` | UNRESOLVED / OPEN |
| R133 | `307288fc-bb31-4c20-baf9-7b0ab10ed07c` | EXPLAINED / OPEN |
| C271 | `308f2b2e-7606-44a7-9269-0831f566efe4` | EXPLAINED / OPEN |
| R70 | `31d96924-9a93-4cc5-b773-6fae8b152cb3` | EXPLAINED / OPEN |
| L87 | `321a6e53-72a4-4f29-96c6-e9cc77a05fb2` | EXPLAINED / OPEN |
| C26 | `324cab35-cd42-455e-b3ef-b8fa1cd4bb34` | EXPLAINED / OPEN |
| L97 | `3442df19-76ca-4192-ad88-32f39677cb62` | EXPLAINED / OPEN |
| R135 | `346503e5-eac1-4a5e-b4bf-d7665735fac1` | EXPLAINED / OPEN |
| C67 | `348877a8-116f-4f69-9235-0f0dddc86517` | EXPLAINED / OPEN |
| C174 | `34d681e5-a22d-4b10-9071-f3e9f02c767a` | EXPLAINED / OPEN |
| C101 | `35f0d5e0-c7ce-4fac-83f8-09ed12f94ac5` | EXPLAINED / OPEN |
| C100 | `3643d6ad-8e03-4045-8dfd-364e402a70ff` | EXPLAINED / OPEN |
| R21 | `369c8de1-54df-45d1-ad0a-6bfcb9e78cd8` | EXPLAINED / OPEN |
| L92 | `377bcc99-d402-439f-8c8e-3181554e04e5` | EXPLAINED / OPEN |
| C150 | `395461a4-1d52-402e-b966-952e9d281b64` | EXPLAINED / OPEN |
| C10 | `3b2e2100-2a0d-4193-9587-1554bec7fa74` | EXPLAINED / OPEN |
| C102 | `3f347e4f-5c86-4745-8f43-5ca81ca1d766` | EXPLAINED / OPEN |
| R153 | `44b5be69-bf35-424a-a712-937f65f76043` | UNRESOLVED / OPEN |
| C211 | `474eaf67-7162-43fd-a5b6-896d5460a9c1` | EXPLAINED / OPEN |
| C105 | `4ad14a8c-ffb1-468c-87b6-8a63e89fa2f3` | EXPLAINED / OPEN |
| C307 | `4c0979bc-2fd5-4fdd-a0c1-70f1059f454c` | EXPLAINED / OPEN |
| C69 | `4c96cac2-1841-40f8-9e62-e705b997b16a` | EXPLAINED / OPEN |
| R58 | `4cde65be-6e49-416c-83e9-d14273026419` | EXPLAINED / OPEN |
| R56 | `4d2f17a4-ae7e-42eb-82d7-77fa26d4e585` | EXPLAINED / OPEN |
| FB30 | `4d942c54-9be1-4cb8-bfe6-11de277a0527` | UNRESOLVED / OPEN |
| C345 | `4e106e40-d094-42b8-9255-7f56e030a7df` | EXPLAINED / OPEN |
| L89 | `4e91bb32-a702-4d24-8b28-b59e2ed41fdd` | EXPLAINED / OPEN |
| C347 | `4ea2fd78-147c-45ab-b8d7-997b8d40f384` | EXPLAINED / OPEN |
| C341 | `4f2804e3-d711-4c6b-9557-4ebee648c46c` | EXPLAINED / OPEN |
| R138 | `4f97f1be-3c7c-4e2b-bba3-33f53a69908e` | EXPLAINED / OPEN |
| C21 | `50258826-ba35-4914-9c65-82e4398995be` | EXPLAINED / OPEN |
| C73 | `51532ef0-b0d3-4b51-b584-417e44f4610d` | EXPLAINED / OPEN |
| C74 | `519d472d-7d4a-4fb0-8e7a-bf579639a77f` | EXPLAINED / OPEN |
| R74 | `519f5457-a812-4f61-8046-cf56f228cc05` | EXPLAINED / OPEN |
| C153 | `52e25033-3499-445a-84c3-fe45a4478a21` | EXPLAINED / OPEN |
| R60 | `5322be28-699d-4125-8550-c78ac6c282bc` | EXPLAINED / OPEN |
| R120 | `53253b62-881f-4e07-aee5-7ce8ed527c44` | EXPLAINED / OPEN |
| C65 | `532f4562-f559-4ba6-897d-e93750e99d7a` | EXPLAINED / OPEN |
| R55 | `5341b469-a0bc-4ee6-95a6-d2ca0080ba66` | EXPLAINED / OPEN |
| C75 | `53f822c1-3d36-40a8-9a00-d472a87254fc` | EXPLAINED / OPEN |
| R81 | `559fb871-5b96-4a5c-a165-c2caf3c40691` | EXPLAINED / OPEN |
| R140 | `5712f31e-3550-4acc-9717-05d66d50ccd5` | EXPLAINED / OPEN |
| C7 | `57ea502b-9b01-4f2c-8cb7-6edeeae3cd5c` | EXPLAINED / OPEN |
| R124 | `5b52f4ec-778d-4259-ba1f-cd5b97729f85` | EXPLAINED / OPEN |
| C212 | `5ba273bc-f976-46a9-80ca-f78d1f0da304` | EXPLAINED / OPEN |
| R20 | `5bdceea8-79b1-4505-873a-4a269d14fcad` | EXPLAINED / OPEN |
| R125 | `5bf473b8-ad0e-4f34-bf0f-df6c35f92f69` | EXPLAINED / OPEN |
| R142 | `5c49a8cb-4e82-46f2-a602-9229148f6b4b` | EXPLAINED / OPEN |
| C8 | `5ddba58a-e65b-4077-a357-3627c096cd99` | EXPLAINED / OPEN |
| C23 | `608b972d-8b07-4c59-b95e-452a0dd8a303` | EXPLAINED / OPEN |
| C224 | `618b9f37-c69e-49f9-8fc1-4e7549a46217` | EXPLAINED / OPEN |
| C282 | `6263d900-9494-4d14-af9d-a9685f317ff3` | EXPLAINED / OPEN |
| R145 | `6362d076-ee4e-47c8-b0ea-20210bc4a0a0` | EXPLAINED / OPEN |
| C152 | `63e9f966-04bd-4dc0-86a2-03b102c2ae5d` | EXPLAINED / OPEN |
| R155 | `63f47385-0a6d-40bd-a838-e1f71506ef96` | EXPLAINED / OPEN |
| FB33 | `65f7194b-ff8c-4f19-b1ad-14692c8b33ec` | EXPLAINED / OPEN |
| R126 | `6806773f-91b2-47bb-bee2-3e2f21e60952` | EXPLAINED / OPEN |
| C280 | `6a733969-dca4-428d-8e6d-beb52f28b0c4` | EXPLAINED / OPEN |
| C157 | `6df4a032-5462-4d0c-98a9-f60eafd1b1aa` | EXPLAINED / OPEN |
| C225 | `6f127772-bb57-456c-bd07-e681809b84a2` | EXPLAINED / OPEN |
| R152 | `6fd23906-e55b-4552-a82e-572b865bac8a` | EXPLAINED / OPEN |
| R61 | `6fd539c3-7ee1-47f7-adf4-35aa75bcc6a9` | EXPLAINED / OPEN |
| C83 | `708fe0f2-de29-424a-9ca0-e18e1be0125f` | EXPLAINED / OPEN |
| C25 | `72b228c7-0b35-44c5-879a-7aa225b1c5a3` | EXPLAINED / OPEN |
| R149 | `72e37545-1419-413a-8afb-c72829e0a26d` | EXPLAINED / OPEN |
| C260 | `73d4b922-3396-4da6-bb1d-e49cc358f9bc` | EXPLAINED / OPEN |
| R4 | `746a876d-2759-4616-91ba-cb208c9c4204` | EXPLAINED / OPEN |
| L93 | `74c2d609-4c8f-4f01-ab20-ef2ec367ba28` | EXPLAINED / OPEN |
| C24 | `74d38a50-01f3-455e-8505-9e28bc3fb30a` | EXPLAINED / OPEN |
| C70 | `758e873c-b066-43e7-af17-27c129301c2e` | EXPLAINED / OPEN |
| C344 | `76a7c03f-4de4-4469-93bf-d7c3898dc00d` | EXPLAINED / OPEN |
| R144 | `770e337d-b627-422a-82f6-7ba2dc8c3cfa` | EXPLAINED / OPEN |
| R151 | `7892aa5a-d2fc-42fa-a7d9-5b5ea0e355dc` | EXPLAINED / OPEN |
| R136 | `78d14b32-d9e9-44f2-a38d-423530a63706` | EXPLAINED / OPEN |
| C81 | `7c02f7aa-415d-453c-8580-261af2bb3daf` | EXPLAINED / OPEN |
| R22 | `7c3bb7d9-d8ac-45ad-a1b0-4f4cc7448f9f` | EXPLAINED / OPEN |
| C27 | `7c489cb8-b3ae-4b6d-80c6-aff8ac53d94b` | EXPLAINED / OPEN |
| R147 | `7f166d73-a8ac-4d70-945c-e9a166ae593c` | EXPLAINED / OPEN |
| R30 | `7f1b8842-aeed-4abb-9851-dc1169488cfd` | EXPLAINED / OPEN |
| C68 | `80365c74-caac-450f-bf33-b37f7bf6d3ad` | EXPLAINED / OPEN |
| R139 | `8046e51b-a591-4b58-a515-aab2075fa80d` | EXPLAINED / OPEN |
| R33 | `82ce124b-b829-47c1-9a59-fe97570865be` | EXPLAINED / OPEN |
| R50 | `841bc310-bc59-4038-9dee-8fc3d4343272` | EXPLAINED / OPEN |
| R75 | `854295be-f744-4ff1-bb9c-b22fc8fde380` | EXPLAINED / OPEN |
| R141 | `8562e144-1dca-424b-b9b1-60afbfc73a07` | EXPLAINED / OPEN |
| R72 | `85e5ee24-c27c-4a09-9c4d-c658e8f2984e` | EXPLAINED / OPEN |
| C11 | `876c0b34-ffbc-49c3-971b-97249842839d` | UNRESOLVED / OPEN |
| C254 | `89d1910a-e68b-4ef5-97c1-321f3d6c11d9` | EXPLAINED / OPEN |
| R59 | `8b54ff91-b90a-42b0-b24f-209fb28ccc14` | EXPLAINED / OPEN |
| C283 | `8f6c3e21-0183-48df-9d8a-7564b4413650` | EXPLAINED / OPEN |
| C266 | `9232f5c8-9af0-4bfd-ac40-993b2030a2b1` | EXPLAINED / OPEN |
| R42 | `95172890-8d9d-461a-9e3e-3bb121590473` | EXPLAINED / OPEN |
| FB32 | `95e611df-8f86-40dd-b2e4-a679dcbdf620` | EXPLAINED / OPEN |
| C277 | `97025b05-cc6f-46f0-95ea-4f40ce26d2d2` | EXPLAINED / OPEN |
| C151 | `9737d659-a943-42dc-bfdf-a4ba38e7bbd4` | EXPLAINED / OPEN |
| C270 | `9743a05e-15a7-4e94-8bd7-a0364f9cb743` | EXPLAINED / OPEN |
| L94 | `9851a118-d1fd-472a-8cdf-506150bd9653` | EXPLAINED / OPEN |
| C213 | `991b18a4-3e60-49fe-aab4-be1235811f7e` | EXPLAINED / OPEN |
| C214 | `9a45db7d-c9e6-417a-b524-9a23715d1eef` | EXPLAINED / OPEN |
| L84 | `9cc2c613-cfc6-4b4a-a3fb-ab3662b1809d` | EXPLAINED / OPEN |
| R79 | `9cdb6a34-ce96-4af3-8c67-12df8f29d1ee` | EXPLAINED / OPEN |
| R80 | `a0974d4c-e519-4b2b-aafc-52310d0c951c` | EXPLAINED / OPEN |
| C343 | `a1332e69-0f92-4f0e-8c1d-2cf0c45ed46f` | EXPLAINED / OPEN |
| R121 | `a1655986-5465-43c8-b6dc-4042ad9edc11` | EXPLAINED / OPEN |
| R2 | `a29ebef9-9129-40fa-ad2b-84022a5608e0` | EXPLAINED / OPEN |
| R3 | `a312f208-b4d9-431a-9a90-0eb89232fbf2` | EXPLAINED / OPEN |
| R94 | `a776356f-e776-43cd-a6c7-3625fb811b8c` | EXPLAINED / OPEN |
| R134 | `a83d6893-d2ea-4a22-b819-4c5946a87241` | UNRESOLVED / OPEN |
| C28 | `a964f72b-5ab0-4c54-9414-cd2315f5c1c0` | EXPLAINED / OPEN |
| C93 | `aa2c9232-a1f8-46df-9cbe-840d876da305` | EXPLAINED / OPEN |
| L95 | `aa3407ea-eb92-4cda-a40a-67ed4e9d9fd7` | EXPLAINED / OPEN |
| C76 | `ac34c99a-894a-4418-a1eb-9ab4b82b2b0c` | EXPLAINED / OPEN |
| R148 | `adc247c4-555c-4188-8902-ea85e5d5a0b2` | EXPLAINED / OPEN |
| R51 | `ae6b7767-a690-4862-8ae2-276683c95343` | EXPLAINED / OPEN |
| R156 | `aef29995-2aea-4b39-8642-54b5c87f5185` | UNRESOLVED / OPEN |
| C6 | `b0b8cf80-c120-4b38-94b5-e0a144ef8171` | EXPLAINED / OPEN |
| C80 | `b2a8298d-0680-4081-b21a-1e988ed9abd5` | EXPLAINED / OPEN |
| R78 | `b3f44c12-ef02-489b-83aa-068dd370813f` | EXPLAINED / OPEN |
| R161 | `b53ff4d7-9333-4615-96be-605875eaec69` | EXPLAINED / OPEN |
| R54 | `b9c141e0-b522-4b66-86ca-fa1e507bf865` | UNRESOLVED / OPEN |
| R143 | `ba5ba36b-e4c5-47cd-942b-8e46b85f32e4` | EXPLAINED / OPEN |
| C279 | `ba5f3710-97bd-4dc3-96f4-cf35aeaf0687` | EXPLAINED / OPEN |
| L86 | `bbc3dfe4-3351-40fa-b2ee-4a35c68eaa65` | EXPLAINED / OPEN |
| R154 | `c1a18af0-c0da-4d01-81b9-ff1e9be98a4d` | EXPLAINED / OPEN |
| R77 | `c551ee1e-781d-4e07-bbf0-84850a83f8a1` | EXPLAINED / OPEN |
| R32 | `c5b9e726-c2dc-4b35-b495-866a9b80f0ef` | EXPLAINED / OPEN |
| L88 | `c8641928-76e9-4ac9-ba9b-10dc26db5b63` | EXPLAINED / OPEN |
| C64 | `ca48201c-77c3-4b75-a9b2-8c7df3040c16` | EXPLAINED / OPEN |
| C268 | `cefb2525-6081-43d1-9d36-13b47dd0a69c` | EXPLAINED / OPEN |
| R127 | `cfaea55a-eb3e-4d1d-adf3-7a981ba99f98` | EXPLAINED / OPEN |
| R129 | `d0d41701-1c56-4fa7-bbf0-eba07f5e36b8` | EXPLAINED / OPEN |
| R93 | `d26e35e6-d109-4ecf-b55a-e02033e57099` | EXPLAINED / OPEN |
