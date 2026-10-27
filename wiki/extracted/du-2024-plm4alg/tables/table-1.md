# Table 1 — du-2024-plm4alg

**Caption (verbatim):** Table 1. Available ESM-2 Pretrained Models<sup>a</sup>

**Page:** 4 (PDF page index)
- read_via: layout-tool, visual
- read_via notes: Docling 2.140.0 gave the table structure; every cell was verified against the
  300 dpi render of page 4
- tool: Docling 2.140.0, verified by hand

| pretrained model name   |   number of layers | number of parameters   |   output dimensions |
|:------------------------|-------------------:|:-----------------------|--------------------:|
| esm2_t48_15B_UR50D<sup>a</sup> |                 48 | 15 billion             |                5120 |
| esm2_t36_3B_UR50D       |                 36 | 3 billion              |                2560 |
| esm2_t33_650M_UR50D     |                 33 | 650 million            |                1280 |
| esm2_t30_150M_UR50D     |                 30 | 150 million            |                 640 |
| esm2_t12_35M_UR50D      |                 12 | 35 million             |                 480 |
| esm2_t6_8M_UR50D        |                  6 | 8 million              |                 320 |

**Footnote (verbatim):** <sup>a</sup>This pretrained model was not selected because of the excessive
computation demands in sequence embeddings.

**Notes on reading**
- 6 data rows. The six rows are the full public ESM-2 family; the first was excluded from this study
  for the reason given in the footnote, so only five output dimensions (2560, 1280, 640, 480, 320)
  appear in the models of Table 2 and in Fig. 1a.
- "number of parameters" is printed in words ("15 billion", "650 million"), not as digits, and is
  copied that way.
