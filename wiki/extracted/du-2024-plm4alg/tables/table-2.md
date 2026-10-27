# Table 2 — du-2024-plm4alg

**Caption (verbatim):** Table 2. Comparison between pLM4Alg and Machine Learning-Based Allergenic Sequence Prediction Models<sup>a</sup>

**Page:** 5 (PDF page index)
- read_via: layout-tool, visual
- read_via notes: Docling 2.140.0 gave the table structure; every cell was verified against the
  300 dpi render of page 5
- tool: Docling 2.140.0, verified by hand

| project name b    |   data set | ACC (%)    | Sn (%)     | Sp (%)     | MCC           | AUC           | web server working   |   year release |   ref. |
|:------------------|-----------:|:-----------|:-----------|:-----------|:--------------|:--------------|:---------------------|---------------:|-------:|
| pLM4Alg-2560      |      16058 | 95.1 ± 0.4 | 94.2 ± 0.7 | 96.0 ± 0.4 | 0.902 ± 0.008 | 0.990 ± 0.001 | yes                  |           2023 |        |
| pLM4Alg-1280      |      16058 | 94.7 ± 0.4 | 93.5 ± 0.6 | 95.9 ± 0.4 | 0.894 ± 0.009 | 0.988 ± 0.001 | yes                  |           2023 |        |
| pLM4Alg-640       |      16058 | 94.4 ± 0.4 | 93.3 ± 0.6 | 95.4 ± 0.4 | 0.888 ± 0.008 | 0.986 ± 0.002 | yes                  |           2023 |        |
| pLM4Alg-480       |      16058 | 94.0 ± 0.4 | 93.0 ± 0.8 | 95.1 ± 0.5 | 0.881 ± 0.008 | 0.985 ± 0.002 | yes                  |           2023 |        |
| pLM4Alg-320       |      16058 | 93.4 ± 0.3 | 91.9 ± 0.6 | 94.9 ± 0.6 | 0.869 ± 0.006 | 0.981 ± 0.001 | yes                  |           2023 |        |
| AlgPred 2.0       |      20150 | 92.7       | 94.04      | 91.46      | 0.86          | 0.97          | yes                  |           2021 |      5 |
| AllerStat c       |      21154 | N/A        | N/A        | N/A        | 0.4495        | 0.878         | no                   |           2023 |     26 |
| not specified-1 c |       1183 | 93.1 ± 1.5 | N/A        | N/A        | N/A           | 0.9578        | no                   |           2021 |     22 |
| not specified-2 c |     525745 | 88         | 91         | 87         | 0.32          | N/A           | no                   |           2019 |     24 |
| not specified-3   |        954 | 93         | 90         | 95         | 0.86          | 0.98          | no                   |           2023 |     21 |
| not specified-4   |       2000 | 69.66      | N/A        | N/A        | N/A           | 0.764         | no                   |           2023 |     14 |
| not specified-5 d |        178 | 88.24      | 83.82      | 90.91      | 0.74          | N/A           | no                   |           2020 |     23 |
| Allerdictor c     |      42977 | N/A        | N/A        | N/A        | N/A           | 0.969 ± 0.005 | no                   |           2014 |     25 |
| AllerTOPv2        |       4854 | 88.7       | 86.7       | 90.7       | 0.775         | N/A           | yes                  |           2014 |     19 |
| AllergenFP        |       4854 | 87.9       | 86.8       | 89.1       | 0.759         | N/A           | yes                  |           2014 |     28 |

**Footnotes (verbatim)**

<sup>a</sup>Note: N/A: not available; ACC: accuracy; Sn: sensitivity; Sp: specificity; MCC: Matthews
correlation coefficient; and AUC: Area under the curve.

<sup>b</sup>The number after the hyphen sign represents output dimension of the specific pretrained
ESM-2 pLMs (e.g., pLM4Alg-320* represents the model that was developed based on pretrained pLM
esm2_t6_8M_UR50D where the output dimension after embeddings is 320).

<sup>c</sup>Imbalanced data set (3907 allergenic sequences and 39 070 nonallergenic sequences for
Allerdictor; 2248 allergenic sequences and 18 906 nonallergenic sequences for AllerStat; 583
allergenic sequences and 600 nonallergenic sequences for the Not specified-1; 1673 allergenic
sequences and 524 072 nonallergenic sequences for the Not specified-2).

<sup>d</sup>This model is for classifying plant and animal allergens.

**Notes on reading**
- 14 data rows: the five pLM4Alg variants, then nine published comparators.
- The five pLM4Alg rows carry a standard deviation (± over the 10 random data-set divisions); most
  comparator rows give a single figure with no spread, and `N/A` is used where a metric was not
  reported. The two kinds of value are therefore not directly comparable.
- The "data set" column is the total sequence count, which for pLM4Alg is 16 058 = 8029 allergenic +
  8029 non-allergenic. Footnote c records that four of the comparators used imbalanced sets.
- The "ref." column is empty for the five pLM4Alg rows, this study being the source of them.
