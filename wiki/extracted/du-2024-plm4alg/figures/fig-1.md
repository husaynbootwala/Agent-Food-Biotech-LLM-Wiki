# Fig. 1 — du-2024-plm4alg

**Caption (verbatim):** Figure 1. Schematic framework of pLM4Alg model development (a) and detailed architecture of ESM-2 protein language models and convolutional neural network (CNN) models (b).

**Page:** 2 (PDF page index) · **Image file:** `fig-1.png` (embedded raster, 2092 × 1168 px, exported losslessly)
- read_via: visual, text-layer
- read_via notes: both panels were read from the exported raster; the caption comes from the text layer

## Panel (a) — model development, three stages left to right

**Dataset construction** (dashed purple box). Two collections feed it:
- `Allergen collection`: `22330 sequences retrieved from public databases` → (arrow labelled
  `Remove duplicated sequences & length>900`) → `8029 sequences` → a small inset histogram of the
  length distribution.
- `Non-allergen collection`: `557590 sequences retrieved from UniProt`, with an arrow labelled
  `Selected 8029 non-allergenic sequences based on the length distribution of allergenic sequences`.
- The five source logos drawn beside the collections: **ALLERGOME**, **UniProt**, **COMPARE**,
  **ALLERGEN ONLINE**, **IUIS** (International Union of Immunological Societies).
- Both arrows converge on `8029 Allergenic and 8029 Non-allergenic sequences`.

**Sequence embeddings & preprocessing** (dashed orange box).
- A column headed `Output dimension` pairs each dimension with its pretrained model:
  `2560 — esm2_t36_3B_UR50D`, `1280 — esm2_t33_650M_UR50D`, `640 — esm2_t30_150M_UR50D`,
  `480 — esm2_t12_35M_UR50D`, `320 — esm2_t6_8M_UR50D`, under the label
  `ESM-2 protein language models`.
- A brace carries them to `Protein/peptide sequence` (`n residues`) → (arrow labelled
  `Protein/peptide embeddings with protein language models`) → a vector `[0.5, 0.7, 0.1, …….]`
  annotated `1*Output dimension` → (arrow labelled `Dataset division at ratio of 8:2`) →
  `Training dataset` and `Test dataset`, with `Normalization` applied beneath.

**Model development** (dashed red box).
- `Training dataset` annotated `6423 allergens / 6423 non-allergens`, with `CNN model` entering from
  the right.
- Below it the two output classes, `Allergens` and `Non-allergens`.
- An arrow labelled `10 randomly dataset division` leads to
  `Model evaluation on test dataset ACC, Sn, Sp, MCC, AUC`.

## Panel (b) — architectures

**ESM-2 architecture** (left): `Input sequence n residues` → `Tokenization` →
`Modified BERT model n layers` (drawn as a shaded block) → `Output of last hidden state
n*1*Output dimension` → an operation labelled `Averaging` → `Sequence embedding 1*Output dimension`.

**CNN architecture** (right, reached by a wide arrow): `Embedding (1*Output dimension)` → `Conv1D` →
`MaxPooling 1D` → `Flatten layer` → `Dense layer` → `Output layer 1*2`, whose two nodes are labelled
`Yes` and `No`.

## Labelled values

| Label on the figure | Value |
|---|---|
| Allergenic sequences retrieved | 22330 |
| Allergenic sequences after deduplication and the length filter | 8029 |
| Non-allergenic sequences retrieved from UniProt | 557590 |
| Non-allergenic sequences selected | 8029 |
| Length filter | length > 900 removed |
| Train/test split | 8:2 |
| Repeats | 10 random dataset divisions |
| Training set composition | 6423 allergens, 6423 non-allergens |
| ESM-2 output dimensions used | 2560, 1280, 640, 480, 320 |

## Cross-check against the text

- The five output dimensions match the five pLM4Alg models of
  [Table 2](../tables/table-2.md) and the five ESM-2 rows of [Table 1](../tables/table-1.md) that
  were not excluded. The 5120-dimension `esm2_t48_15B_UR50D` is in Table 1 but not in this figure,
  which is consistent with Table 1's footnote that it "was not selected because of the excessive
  computation demands in sequence embeddings".
- 8029 + 8029 = 16 058, the "data set" value in all five pLM4Alg rows of Table 2. ✓
- 6423 is 80% of 8029 (8029 × 0.8 = 6423.2), consistent with the stated 8:2 split (ingest
  observation).
- The figure is the only place the five source databases are drawn; the text names ALLERGOME,
  COMPARE, ALLERGEN ONLINE, IUIS and UniProt in §Data Set Construction (p. 3).
