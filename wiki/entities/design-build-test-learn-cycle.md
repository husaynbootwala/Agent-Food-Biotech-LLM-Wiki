---
title: "Design-build-test-learn cycle"
type: entity
category: concept
aliases: ["DBTL", "DBTL cycle", "LDBT", "learn-design-build-test"]
sources: [kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor]
created: 2026-10-22
updated: 2026-10-27
---

# Design-build-test-learn cycle

**Definition:** The traditional iterative framework of synthetic biology, which this source says
[[generative-ai]] is reordering into a learn-design-build-test (LDBT) paradigm, "transforming the process
from rule-based to data-driven design" ([[kim-2026-genai-synbio]] §Introduction, p. 1).

## Key Details

### In [[kim-2026-genai-synbio]] (§Introduction, p. 1)

- The claim in full: "This convergence is now reshaping the synthetic biology design framework from the
  traditional design-build-test-learn (DBTL) cycle toward a learn-design-build-test (LDBT) paradigm,
  transforming the process from rule-based to data-driven design" (p. 1).
- The substance of the reordering is which step comes first. In DBTL, learning is what you do *after* an
  experiment; in LDBT, a model has already learned from existing data before anything is designed, so the
  design step starts from learned priors rather than from rules `(ingest inference)`. The article does
  not spell this out beyond the sentence above.
- It is asserted once, with two citations, and never revisited: no section of the article measures or
  tests the claim, and no result in it is attributed to having adopted LDBT `(ingest observation)`.
- The rest of the article is consistent with the ordering, though: every framework it surveys trains on a
  corpus first and designs second, and its closing argument is that the binding constraint is the
  *learn* step's data — "Data-centric limitations remain a primary constraint in advancing generative
  AI-enabled synthetic biology" (p. 10).
- The article also argues the loop runs both ways: synthetic biology "offers powerful platforms for
  generating such data", so the test step feeds the learn step at scale (p. 10). See
  [[synthetic-biology]].

### In [[shi-2026-ai-enzyme-engineering]] (§1, pp. 1–3; §4, p. 9; §6.3.1, pp. 12–13)

- **Named as the shape of [[directed-evolution]] itself:** "This iterative “design-test-learn” cycle
  mimics natural selection by performing random mutagenesis and high-throughput screening to identify
  variants with improved traits" (§1, pp. 1–3) — the review writes it without the "build" step here.
- **It organises the algorithm survey**, which categorises tools by "their specific roles in the enzyme
  design-build-test-learn cycle" (§4, p. 9).
- **Automation is the stated destination:** autonomous biofoundries "are designed to orchestrate a
  closed-loop “Design-Build-Test-Learn” (DBTL) cycle with minimal human intervention", and by automating
  high-throughput characterisation they "address the persistent “data scarcity” bottleneck, generating
  the massive, standardized data sets required to refine deep learning models beyond their current
  predictive limits" (§6.3.1, pp. 12–13). See [[biofoundry]].

### In [[ullah-2026-enzyme-engineering]] (§2.1, p. 3; §3.5, pp. 7–8; §4.3, pp. 10–12)

- **It is this review's central claim.** Closed-loop DBTL workflows are positioned "as the conceptual and
  practical bridge between classical and AI-assisted enzyme engineering", which makes "the transition
  operational rather than merely conceptual" (§1, p. 2; §2.1, p. 3). The review also derives it from a
  classical limitation: "the experimental bottleneck of both approaches motivated DBTL automation"
  (§2.1, p. 3).
- **How the loop is described:** "computational prediction models are expected to generate enzyme
  variants based on the predicted target enzyme metrics", which automated high-throughput assays then
  test, with the data fed back into the learning algorithms; the design pool is drawn from "rational and
  semirational design, evolutionary elucidation, and partial or complete randomization of the sequence"
  (§3.5, pp. 7–8).
- **Two autonomous platforms, with their search budgets** — the concrete evidence this review adds:
  - SAMPLE improved the thermostability of a glycoside hydrolase "through Gaussian-process-driven
    autonomous agents that devised and executed experiments across 20 iterations while investigating
    less than 2% of the sequence space", combining "cloud-based laboratory automation with Gaussian
    decision making" (§3.5, p. 8).
  - BO-EVO "combined robotic experimentation with [[bayesian-optimization]] to engineer the RhlA enzyme,
    resulting in a 4.8-fold increase in its specificity for rhamnolipid congener biosynthesis while
    examining only 1% of the potential variants" (§3.5, p. 8).
- **Why it matters for the data problem:** DBTL "frameworks further enable the exploration of large
  combinatorial mutation spaces that would be beyond human capability to experimentally scan", moving
  the field "toward autonomous laboratories capable of continuous optimization and real-time decision
  making" (§3.5, p. 8). See [[biofoundry]].
- **Operational, not only computational:** Fig. 6 shows DBTL as "the operational integration of AI with
  robotic automation, microbial expression systems, and high-throughput functional assays for real-time
  iterative optimization", as against the purely computational pipeline of Fig. 3 (§4.3, pp. 10–12).

Where [[shi-2026-ai-enzyme-engineering]] reports how often a design works, this review reports how
little of the space had to be searched; the two sets of numbers measure different things and are not
comparable (ingest observation).


### In [[chen-2020-terpenoid-flavor]]

- **Named once, in the outlook, and as something screening throughput is holding back**:
  "High-throughput (HT) assays are very important to speed-up the design-build-test-learn cycle"
  (§OUTLOOK, p. 8). The constraint it identifies is the *test* step, not design or build.
- **The automation context is stated**: "many laboratories are venturing into automated biofounderies
  to assist strain constructions and screening" (§OUTLOOK, p. 8; the spelling is the source's). See
  [[biofoundry]].
- **What the review describes everywhere else is a hand-guided search, not a closed loop** — the
  [[multidimensional-heuristic-process]], "iterative strain engineering" testing 33 genomic targets,
  and ">30 strain improvement steps" for the β-farnesene strain (§Transcriptional Control, p. 5;
  §Genomic…, p. 7). No model, objective function or automated decision step appears in any of them
  (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| SAMPLE: iterations run | 20 | iterations | not stated (no host given) | in vitro | autonomous Gaussian-process agents with cloud laboratory automation; thermostability | [[ullah-2026-enzyme-engineering]] §3.5, p. 8 |
| SAMPLE: sequence space investigated | less than 2 | % | not stated (no host given) | in silico | as above | [[ullah-2026-enzyme-engineering]] §3.5, p. 8 |
| BO-EVO: specificity increase | 4.8 | -fold | RhlA | in vitro | robotic experimentation with Bayesian optimization; rhamnolipid congener biosynthesis | [[ullah-2026-enzyme-engineering]] §3.5, p. 8 |
| BO-EVO: potential variants examined | only 1 | % | RhlA | in silico | as above | [[ullah-2026-enzyme-engineering]] §3.5, p. 8 |

## Relationships

- **part-of** [[synthetic-biology]] as its design framework
- **contrasts-with** the learn-design-build-test ordering the source says is replacing it
- **uses** [[generative-ai]] and [[machine-learning]] in the learn step
- **used-in-process** [[directed-evolution]] and other iterative engineering campaigns
- **improves** design efficiency when the learn step precedes design, per this source's claim
- **uses** [[bayesian-optimization]] and [[high-throughput-screening]] in the autonomous platforms
  ([[ullah-2026-enzyme-engineering]] §3.5, p. 8)
- **used-by** [[biofoundry]] as the loop it automates

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Introduction, p. 1; §Next frontiers, p. 10
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, pp. 1–3; §4, p. 9; §6.3.1, pp. 12–13
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §1, p. 2; §2.1, p. 3;
  §3.5, pp. 7–8; §4.3, pp. 10–12; Fig. 6, p. 10
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control, p. 5; §Genomic and Strain Optimization, p. 7; §OUTLOOK, p. 8
