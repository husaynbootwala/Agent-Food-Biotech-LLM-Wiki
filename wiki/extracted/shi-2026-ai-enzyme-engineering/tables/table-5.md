# Table 5 — shi-2026-ai-enzyme-engineering

**Caption (verbatim):** Table 5. Quantitative Performance and Validation Metrics of Key AI
Architectures in Enzyme Engineering

**Page:** 11 (PDF page index)
- read_via: visual
- tool: transcribed by hand from two 250 dpi renders of the rotated table region (the page is printed
  in portrait with this table set sideways in the left half). Docling's table structure for this page
  was discarded: it read the rotated cells in the wrong order, merged the two header rows and split
  single cells across columns, so none of its output was usable.

| category | representative tools | accuracy/performance metric | generalization capability | experimental success rate (reported) | ref |
|---|---|---|---|---|---|
| structure prediction | AlphaFold2/AlphaFold3 | pLDDT >90 (high confidence for 60−80% of residues) | high; effective across diverse protein folds | ∼90% for soluble proteins | 9 |
| kinetic prediction | DLKcat/PreKcat | Pearson's r: 0.71 (test set); RMSE: 1.06 | high; scalable for large-scale enzyme library mining and high-throughput screening | expanded coverage 5% to 80%, strong correlation (r:0.94) with experimental data for enzyme mutants | 25 |
| functional annotation | CLEAN/ECNet | F1 score: 0.865 (>50% identity split); F1 score: 0.67 (even at 10% identity) | high; effectively annotates understudied enzymes, corrects mislabeled proteins | in vitro validation SAM hydrolases. Identified the promiscuous enzyme SsFlA with three distinct functions | 33 |
| de novo design | RFdiffusion | in silico success rates: 42.5% for TIM barrels and 54.1% for NTF2 folds. Solves 23 out of 25 functional motif benchmarking problems | extremely high; versatile for designing protein monomers, symmetric oligomers, target-binding proteins, and enzyme active site scaffolds | experimental success rates for de novo binders reached up to 18−44% for specific targets. Validated atomic accuracy for complex symmetric assemblies | 13 |
| de novo design | ProteinMPNN | sequence recovery: 52.4% on native backbones (significantly higher than Rosetta's 32.9%) | high; supports single-chain or multichain coupling; effective for rescuing failed designs from other tools | successfully verified via X-ray crystallography and cryo-EM for monomers, nanoparticles, and oligomers with high structural fidelity | 14 |

**Footnotes and abbreviations:** none printed.

**Notes:**
- No cell is merged and no cell is empty. The "r" of "Pearson's r" is printed in italic; italics are
  not carried into the CSV.
- In the "kinetic prediction" row the source prints "r:0.94" without a space, as transcribed.
- The dashes in "60−80%" and "18−44%" are the minus-like dash the article uses for ranges
  (U+2212), as printed.
- The paragraph that the draft extraction mistook for this caption ("The quantitative benchmarks
  synthesized in Table 5 reveal …") is body text in the left column of p. 10; it is in `fulltext.md`
  under that page, not here.
