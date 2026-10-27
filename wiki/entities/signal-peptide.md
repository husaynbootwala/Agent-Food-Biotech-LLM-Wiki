---
title: "Signal peptide"
type: entity
category: gene-protein
aliases: ["signal peptides", "secretion signal", "presequence"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-26
---

# Signal peptide

**Definition:** "Signal peptides are critical sequence determinants governing secretory-pathway entry,
with selection directly affecting secretion efficiency, misfolding rates, and final protein yield"
([[guo-2026-milk-proteins]] §6.2, p. 18). They are "crucial for the secretion of foreign proteins"
(§3.1, pp. 5–6).

## Key Details

### The classic choices, per host

- In [[trichoderma-reesei]], "the classic *Trichoderma reesei* signal peptide [is] CBH1 (Cel7A)"
  ([[guo-2026-milk-proteins]] §3.1, pp. 5–6). The host "can secrete proteins directly into the
  extracellular space using signal peptides, making downstream collection and purification relatively
  straightforward" (§3.1, p. 6).
- In [[komagataella-phaffii]], "the most commonly used universal signal peptide is the *Saccharomyces
  cerevisiae* α-factor presequence. However, its cleavage and secretion efficiency are
  protein-dependent, so it is often optimized in parallel with native *Pichia* signal peptides, such as
  PHO1" (§3.1, p. 6; [[saccharomyces-cerevisiae]]).
- In *S. cerevisiae* itself, "α-factor is commonly used as a universal signal peptide" (§3.1, p. 7).
- [[escherichia-coli]] secretes protein "into the periplasmic space via a signal peptide, where disulfide
  bonds are formed with the help of the Dsb enzyme system" (§3.1, p. 8;
  [[disulfide-bond-engineering]]).
- For *Corynebacterium glutamicum*, low titers and high native secretion are "constraints that fully
  synthetic signal-peptide libraries are beginning to relieve" (§3.1.1, p. 8).
- Signal-peptide regions can also be a cross-species design input: the three β-lactoglobulin species
  compared "share a highly conserved signal-peptide region at the N-terminus, indicating that their
  secretion pathways and endoplasmic reticulum transport mechanisms are largely consistent"
  (§2.3, p. 4; [[beta-lactoglobulin]]).

### Library screening beats the classic sequence

- "Recently, Ji et al. (2024) constructed a library of 252 filamentous fungal signal peptides and, via
  phylogenetic screening, evaluated 17 candidates. The signal peptides of Cel74A(S2) and Hfb2(S1)
  significantly outperformed the classic CBH1 (Cel7A) signal peptide in terms of yield enhancement"
  ([[guo-2026-milk-proteins]] §3.1, pp. 5–6). The review gives no yield figures for these two
  candidates — `not stated`.
- Signal-peptide adaptation is listed among the conventional levers for raising expression, alongside
  [[codon-optimization]], strong promoters and high-copy plasmids (§3.2, p. 9), and milk protein
  production "requires coordinated optimization of promoters, copy number, codons, and signal peptides"
  (§3.2, p. 9).
- Two Table 1 programmes used it directly: human α-lactalbumin in [[bacillus-subtilis]] via "screening
  of promoters and signal peptides", and human lactoferrin in [[komagataella-phaffii]] via
  "signal-peptide screening and coexpressed protein kinases" (Table 1, pp. 11–12;
  [[alpha-lactalbumin]], [[lactoferrin]]).

### AI-designed signal peptides

- "Historically, optimization relied on natural sequence screening or empirical mutagenesis, approaches
  constrained by large search spaces and modest efficiency gains. Machine learning and deep learning now
  offer fundamentally new design strategies" ([[guo-2026-milk-proteins]] §6.2, p. 18).
- [[spgo]] is "a deep generative model integrating rule-based constraints that designs signal peptides
  through partitioned modeling of the N-, H-, and C-regions of Sec-type sequences. SPgo-designed
  peptides outperformed native counterparts across diverse protein classes, with one designed sequence
  enabling secretory expression of a snake venom peptide at 154 mg/L, approximately 150-fold above
  conventional intracellular systems, demonstrating that computationally designed signal peptides can
  substantially surpass the performance ceiling imposed by natural sequences" (§6.2, p. 18). Table 2
  records the same work as combining "rule-based domain assembly with a Transformer-based generative
  model for de novo Sec-type signal peptides", with designs that "consistently outperformed natural
  counterparts across fluorescent proteins, industrial enzymes, and bioactive peptides"
  (Table 2, pp. 17–18).
- "Machine learning can also be integrated with directed evolution to identify transferable sequence
  features underlying high-secretion phenotypes. Wu et al. constructed a library of 447 variants based
  on the XPR2-presignal peptide in *Yarrowia lipolytica* and applied machine learning to decode the
  sequence determinants of high secretion. This approach identified signal peptides that increased
  extracellular NanoLuc activity by up to 2.91-fold, with demonstrated transferability to
  β-galactosidase, α-amylase, and PET hydrolase" (§6.2, p. 18).
- "Together, these studies establish that signal-peptide performance encodes learnable and
  reconstructible sequence logic" (§6.2, p. 18).
- Signal-peptide design is one of three applications the review calls "the most operationally tractable"
  at the current stage of AI adoption, alongside host-specific codon optimization and medium and feeding
  optimization (§6, p. 16). Machine-learning-guided signal-peptide screening is also listed in Table 2
  as a route to "predicted signal-peptide cleavage and host-dependent secretion performance"
  (Table 2, pp. 17–18).

> [!uncertain] Results are not milk-protein results
> The review itself warns that the Table 2 methods "were developed in broader recombinant-protein or
> biomanufacturing systems rather than in milk-protein-specific workflows, so their value lies in
> transferable strategies for analogous problems rather than in directly solving milk protein
> production" ([[guo-2026-milk-proteins]] §6, p. 16). The 154 mg/L snake venom peptide and the 2.91-fold
> NanoLuc gain are therefore not milk protein titers.

## Quantitative Data

Every number below is reported by this review from a cited primary study; the review itself measured
nothing.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Size of the filamentous-fungal signal-peptide library | 252 | signal peptides | filamentous fungi (library source); tested in [[trichoderma-reesei]] | not stated | phylogenetic screening | [[guo-2026-milk-proteins]] §3.1, pp. 5–6 |
| Candidates taken forward from that library | 17 | signal peptides | [[trichoderma-reesei]] | not stated | phylogenetic screening; Cel74A(S2) and Hfb2(S1) best | [[guo-2026-milk-proteins]] §3.1, pp. 5–6 |
| Titer of a snake venom peptide with an SPgo-designed signal peptide | 154 | mg/L | not stated (host not named) | not stated | secretory expression; no temperature, pH or volume stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Gain over conventional intracellular expression | approximately 150 | fold | not stated (host not named) | not stated | SPgo-designed signal peptide vs conventional intracellular systems | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Size of the XPR2-presignal-peptide variant library | 447 | variants | *Yarrowia lipolytica* | not stated | machine learning applied to decode secretion determinants | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Increase in extracellular NanoLuc activity | up to 2.91 | fold | *Yarrowia lipolytica* | not stated | best variants from the 447-member library; transferable to β-galactosidase, α-amylase and PET hydrolase | [[guo-2026-milk-proteins]] §6.2, p. 18 |

### In [[lu-2026-microbial-proteins]]: the recurring lever (§2.1.1, p. 4; §2.5.1, p. 11; §2.5.2, p. 11; §2.6.1, p. 12; §2.6.2, pp. 12–13)

- **A point mutation in one changed the leading S-Hb titer:** secretory soy leghemoglobin reached
  1100 mg/L in [[komagataella-phaffii]] "using a mutated α-Mat signal peptide (V50A) and optimized
  methanol feeding", before further work took it to 6000 mg/L (§2.1.1, p. 4).
- **It is what makes a protease extracellular:** in [[escherichia-coli]], "signal peptide
  engineering increased extracellular protease activity from 61.6 ± 9.6 U/mL to 5200 ± 230 U/mL,
  raising the extracellular activity percentage from 10% to 91.5%" (§2.5.1, p. 11).
- **Screened, not designed, for amylase:** "screening of efficient signal peptides, multicopy
  integration, and engineering of 31 chaperones and 11 vesicle transport factors collectively
  increased production 3.4-fold" in *P. pastoris* (§2.5.2, p. 11).
- **Decisive for silk in a Gram-positive host:** secretory production in [[bacillus-megaterium]] ran
  "via the Sec secretion pathway, with signal sequence selection identified as critical for
  successful extracellular localization" (§2.6.1, p. 12).
- **And irrelevant in one host**, which is why the review singles it out:
  [[brevibacillus-choshinensis]] "achieved extracellular secretion of Rec1 resilin regardless of
  signal peptide type" (§2.6.2, pp. 12–13).

## Relationships

- **part-of** expression cassette design for [[precision-fermentation]] (§3.2, p. 9)
- **used-in-process** [[precision-fermentation]] (§3.1, pp. 5–6)
- **improves** secretion efficiency and final protein yield; it also affects misfolding rates
  (§6.2, p. 18)
- **used-by** [[trichoderma-reesei]], [[komagataella-phaffii]], [[saccharomyces-cerevisiae]],
  [[escherichia-coli]], [[bacillus-subtilis]] (§3.1, pp. 5–8)
- **used-in-process** expression of [[lactoferrin]] and [[alpha-lactalbumin]]
  (Table 1, pp. 11–12)
- **produced-by** [[spgo]] — de novo Sec-type signal peptides are generated by it (§6.2, p. 18)
- **contrasts-with** [[codon-optimization]] — a parallel lever on the same expression problem, acting at
  secretion rather than translation (§3.2, p. 9; §6.1, p. 16)
- **measured-by** [[titer]] (§6.2, p. 18)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.3, p. 4; §3.1, pp. 5–8;
  §3.1.1, p. 8; §3.2, p. 9; Table 1, pp. 11–12; §6, p. 16; Table 2, pp. 17–18; §6.2, p. 18
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.5.1, p. 11; §2.5.2,
  p. 11; §2.6.1, p. 12; §2.6.2, pp. 12–13
