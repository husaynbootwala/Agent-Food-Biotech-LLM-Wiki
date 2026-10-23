---
title: "Design-build-test-learn cycle"
type: entity
category: concept
aliases: ["DBTL", "DBTL cycle", "LDBT", "learn-design-build-test"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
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

## Relationships

- **part-of** [[synthetic-biology]] as its design framework
- **contrasts-with** the learn-design-build-test ordering the source says is replacing it
- **uses** [[generative-ai]] and [[machine-learning]] in the learn step
- **used-in-process** [[directed-evolution]] and other iterative engineering campaigns
- **improves** design efficiency when the learn step precedes design, per this source's claim

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Introduction, p. 1; §Next frontiers, p. 10
