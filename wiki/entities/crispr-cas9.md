---
title: "CRISPR-Cas9"
type: entity
category: engineering-method
aliases: ["CRISPR", "CRISPR/Cas9", "Cas9"]
sources: [kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor, yin-2024-dcpf1-glutamicum]
created: 2026-10-22
updated: 2026-10-27
---

# CRISPR-Cas9

**Definition:** A gene-editing system, treated by the article as one of the "gene-editing modules" of
synthetic biology whose AI-guided development spans "activity prediction, optimization of guide RNA
(gRNA) and CRISPR systems, and, more recently, de novo generation of gRNAs and CRISPR systems"
([[kim-2026-genai-synbio]] p. 8). Fig. 4A draws it as a grey effector blob labelled "Cas" holding a
yellow strand labelled "gRNA" base-paired within a DNA duplex, with two solid triangles marking the
cut sites on the two strands (Fig. 4A, p. 8; image).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 3–4, 8)

The article does not describe the mechanism of CRISPR-Cas9; it appears only as a target or product of
generative design, in four places.

- **As a binder target.** An automated one-shot protein binder design framework yielded, among its
  examples, "a CRISPR-Cas9 binder that modulates gene-editing efficiency", with the framework's
  designs "validated in vitro and in vivo" (p. 3). The direction and size of the modulation are not
  stated. See [[protein-binder]].
- **As a protein to be optimized.** "EVOLVEpro demonstrated functional optimization across diverse
  protein classes, including miniature CRISPR nucleases, antibodies, and RNA polymerases validated in
  human cells and mice" (p. 4); within that framework, "active learning … identifies experiments
  expected to yield maximal information gain and enables the generation of highly active mutants with
  minimal evolutionary cycles" (p. 4). See [[evolvepro]], [[protein-language-model]]. The number of
  cycles and the activity gains are not stated.
- **As a system whose guide RNA is designed.** "A diffusion-based RFM enabled the de novo design of
  structurally constrained single gRNAs with improved performance across CRISPR-Cas9, base editing,
  and prime editing systems, validated in human cells" (p. 8). The improvement is not quantified, and
  guide RNA, base editing and prime editing are mentioned without pages here. See
  [[rna-foundation-model]], [[diffusion-model]].
- **As a system generated de novo.** "Extending this direction, de novo CRISPR system design has been
  achieved using a PLM", by fine-tuning [[progen2]] on CRISPR operons mined from assembled genomes and
  metagenomes to generate Cas9-like effectors that "functioned effectively in human cells"; the one
  the article singles out is [[opencrispr-1]], which it reports as showing "enhanced activity and
  specificity compared with the native" enzyme (p. 8).
- **Where this leaves circuit design.** Gene-editing modules are one of the two module classes the
  article says generative AI has reached, the other being sensors; "circuit-level design remains
  largely unexplored" (p. 7).
- The article gives no editing efficiencies, off-target rates, nuclease sizes or target loci anywhere,
  so this page carries no `## Quantitative Data` table `(ingest observation)`.


### In [[guo-2026-milk-proteins]] (§3.1, pp. 6–8)

- A second source, which reports the system as routine chassis-engineering infrastructure for food
  production hosts rather than as a design target:
  - in [[trichoderma-reesei]], knocking out *agsA*, *agsB*, *sph3* and *uge3* promotes mycelial
    dispersion and so lowers broth viscosity (§3.1, p. 6);
  - in [[komagataella-phaffii]] it "has brought a revolutionary breakthrough compared to traditional
    homologous recombination editing", with efficient seamless knockout and multigene integration after
    optimizing Cas9 expression, promoter choice and ribozyme design (§3.1, pp. 6–7);
  - in [[saccharomyces-cerevisiae]] it is "the most widely used genome editing tool" for overexpression,
    knockout, pathway integration and single-step integration of long synthetic pathways (§3.1, p. 7);
  - in [[bacillus-subtilis]] it allows multisite integration or gene-dose amplification at single loci
    (§3.1, p. 8).

> [!contradiction] Host of the mycelial-dispersion knockout study
> The *agsA*, *agsB*, *sph3* and *uge3* knockouts are placed in [[trichoderma-reesei]] by the text
> (§3.1, p. 6), while the cited reference (Zhou et al. 2025, reference list, p. 24) is titled
> "Engineering Dispersed Mycelium Morphology in *Aspergillus niger* … via CRISPR/Cas9-Mediated Genome
> Editing". The editing method is the same either way; only the host organism is in doubt.
> See [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]].


### In [[chen-2020-terpenoid-flavor]]

- **What it replaced.** "Traditionally, modifying a host's genome involved the use of selection markers,
  which has limited multiplex efficiency and the ability to integrate long sequences into the genome";
  CRISPR-Cas lets researchers "carry out scar-free, multiplexed genomic modifications and examine their
  combinatorial effects" (§Genomic and Strain Optimization, p. 7).
- **Its capacity, quantified**: an optimized system could "knock out 12 kb gene, integrate 8 kb gene
  into the genome, and introduce mutations in up to three genes simultaneously" (§Genomic…, p. 7).
- **What that capacity bought**: "the molecular tool enabled the authors to systematically test 33
  genomic targets and >100 combinations of genome modifications", improving [[beta-carotene]] from
  7.5 to 212 mg/L in batch and to 2.0 g/L in fed-batch (§Genomic…, p. 7). The point the review draws is
  combinatorial rather than mechanistic: the edit is no longer the bottleneck, the search is.
- **A trifunctional variant beat single-gene edits.** CRISPR-AID used "three orthogonal CRISPR proteins
  to control transcriptional activation, transcriptional interference, and gene deletion"; overexpressing
  a rate-limiting enzyme, down-regulating a competing essential gene and deleting a stress-responsive
  regulator at once "led to higher improvement in the β-carotene production than modulating one gene at
  a time" in [[saccharomyces-cerevisiae]] (§Genomic…, p. 7).
- Table 2 credits one result to it directly: 2 g/L β-carotene in [[escherichia-coli]], printed as
  "Crispr-cas9 genome editing" (Table 2, p. 3).

### In [[yin-2024-dcpf1-glutamicum]] (§1, p. 2)

The one source on this page that uses CRISPR **without cutting anything**, and the one that states a
reason for choosing an effector other than Cas9 (the other five name Cas9 or dCas9 without comparing
effectors; ingest observation).

- **The incumbent, as this source frames it:** "Among the various CRISPR systems, Cas9 is the most
  commonly used effector protein", and in *C. glutamicum* "an efficient CRISPR/Cas9-assisted genomic
  editing system was constructed and applied to delete over 10 genes of *C. glutamicum* ATCC 13032
  with a 95% success rate".
- **dCas9 is named with its mutations:** the CRISPRi systems this paper improves on rest on "the dCas9
  protein, which lacks cleavage activity but retains DNA binding capacity owing to two mutations of
  D10A and H840A at RuvC1 and HNH nuclease domains, respectively". The same trick is applied here to
  [[cas12a]] instead, with D917A and E1006A in its RuvC domain.
- **The reason given for leaving Cas9** is entirely about the guide RNA: Cpf1 "possesses both DNase and
  RNase activities, allowing it to process pre-crRNA arrays into mature crRNAs independently and uses
  crRNA alone as a guide rather than tracrRNA", and "the direct repeat sequence of Cpf1 crRNA(∼20 nt)
  is much shorter than the handle sequence of Cas9 crRNA (∼60 nt), which makes synthesis and assembly
  of the Cpf1 crRNA array cheaper and easier". For a paper that regulates nine genes at once from one
  array, that is the deciding property (ingest inference, from the array construction in Table 1 read
  against this passage).
- See [[crispr-transcriptional-regulation]] for what the dead enzyme is then used to do.

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]]: contradiction (within one source); status open

### In [[lu-2026-microbial-proteins]] (§3.3.2, pp. 15–16; §3.3.3, p. 16; §2.5.2, p. 11)

- **Four production strains in this review were built with it**, all on the
  [[heme-biosynthesis-pathway]]: KU70 deletion in [[komagataella-phaffii]] "substantially increased
  homologous recombination efficiency, allowing stable integration of eight heme biosynthesis genes
  and yielding 3500 mg/L Hb in a 10-L bioreactor"; "iterative multimodule optimization" in
  [[corynebacterium-glutamicum]] for a 90.75-fold heme increase; disruption of "genes encoding
  heme-degrading proteins" in [[saccharomyces-cerevisiae]]; and "systematic knockout of eight genes
  that inhibit heme or Hb synthesis" in [[kluyveromyces-marxianus]], of which lsc1 and ssn3 gave the
  best yield (§3.3.2, pp. 15–16).
- It is also used outside globins, to integrate a chaperone gene: the native PPIase was coexpressed
  in [[bacillus-subtilis]] "via Clustered Regularly Interspaced Short Palindromic
  Repeats-associated protein 9 (CRISPR/Cas9) genomic integration" (§2.5.2, p. 11). See
  [[chaperone-coexpression]].
- **The mechanism as the review states it:** "originally derived from bacterial adaptive immunity,
  [it] enables programmable genome editing through guide-RNA directed Cas9 endonuclease cleavage
  followed by nonhomologous end joining or homology-directed repair" (§3.3.2, p. 15), and it is "the
  cornerstone of modern metabolic engineering" because the other engineering strata depend on it
  (§3.3.1, p. 15).
- **Its regulatory consequence is the review's own topic.** Edits are classified SDN1, SDN2 or SDN3,
  and jurisdictions treat them differently — generally exempt in the US for SDN1 and SDN2, no
  exemption in the EU (§3.3.3, p. 16). See [[genetically-modified-microorganism]].
- **Its costs:** "High-fidelity CRISPR systems reduce off-target effects but often lower editing
  efficiency, prolonging development" (§3.3.3, p. 16).

### In [[ullah-2026-enzyme-engineering]] (§4.3, p. 12)

- **Named as one of three synthetic-biology platforms** for putting designed enzymes into a cell: "The
  platforms used in synthetic biology include DNA assembly, the CRISPR/Cas system for genome editing,
  and transcriptional circuits to engineer AI-optimized enzymes within a microbial chassis" (§4.3,
  p. 12).
- That is the whole of its treatment here: no guide design, delivery method, editing efficiency or
  organism is given (ingest observation).

## Relationships

- **part-of** the gene-editing modules of [[synthetic-gene-circuit]] design (pp. 7–8)
- **used-by** [[evolvepro]], which optimized miniature CRISPR nucleases (p. 4), and [[progen2]], which
  generated Cas9-like effectors (p. 8)
- **used-by** [[protein-binder]] design as a target: a designed binder "modulates gene-editing
  efficiency" (p. 3)
- **contrasts-with** [[opencrispr-1]], the AI-generated effector reported to exceed native
  *Streptococcus pyogenes* Cas9 in activity and specificity (p. 8)
- **uses** guide RNAs, designed de novo by a diffusion-based RNA foundation model (p. 8); guide RNA
  has no page here
- **used-in-process** gene editing in human cells; also validated in mice via [[evolvepro]]
  (pp. 4, 8)
- **validated-by** experiments in human cells and mice, none of them quantified in this source
  (pp. 4, 8)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3–4; pp. 7–8; Fig. 4A, p. 8
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, pp. 6–8; reference list, p. 24
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.2, p. 11; §3.3.1, p. 15; §3.3.2,
  pp. 15–16; §3.3.3, p. 16
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.3, p. 12
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Genomic and Strain Optimization, p. 7; Table 2, p. 3
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 2
