---
title: "Beta-galactosidase"
type: entity
category: enzyme
aliases: ["β-galactosidase"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-25
---

# Beta-galactosidase

**Definition:** The enzyme engineered in this review for galactooligosaccharide (GOS) production, where
"combined sequence alignment and flexible region modification led to significant gains in both hydrolytic
and transglycosylation activity" ([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7; Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.4.1, p. 7; Table 2, p. 7) |
| Mutations | not stated; the review names only the class of target, "flexible region modification" (§3.4.1, p. 7) |
| Screening or selection method | sequence alignment combined with flexible-region analysis; no experimental screen is described (§3.4.1, p. 7; Table 2, p. 7) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "4.8-fold increase in kcat/Km; GOS yield reached 47.9%" (Table 2, p. 7); the body text reports the same work qualitatively as "significant gains in both hydrolytic and transglycosylation activity" (§3.4.1, p. 7) |
| Approach combination | two signals combined: conservation from a multiple sequence alignment and flexibility from structure, used together to choose the regions to modify (§3.4.1, p. 7; Table 2, p. 7) |
| Source wording | "in the production of galactooligosaccharides (GOS), the engineering of beta-galactosidase through combined sequence alignment and flexible region modification led to significant gains in both hydrolytic and transglycosylation activity." (§3.4.1, p. 7) |
| Classification rationale | `Semi-rational design`: alignment and flexibility analysis narrow the target regions without a screened library or evolution rounds (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.1, p. 7; Table 2, p. 7)

- **Two activities improved at once.** The enzyme both hydrolyses and transglycosylates; GOS production
  depends on the second, and the review reports gains in both rather than a trade between them (§3.4.1,
  p. 7).
- **A product yield, not only a rate.** Table 2 records "GOS yield reached 47.9%" beside the 4.8-fold
  kcat/Km increase — one of the few cases in the review where a process output, not just an enzyme
  property, is given (Table 2, p. 7; ingest observation).
- **Its place in the argument:** the case sits with [[lipase]] and [[xylanase]] among the examples that
  "highlight AI's ability to precisely locate and modify structural “hinges”" (§3.4.1, p. 7).
- The review gives no temperature, pH, lactose concentration or reaction time for the GOS yield, so the
  47.9 % cannot be compared with yields reported elsewhere (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase in kcat/Km | 4.8 | -fold | β-galactosidase; source organism not stated | in vitro | sequence alignment and flexible region modification; buffer, pH, temperature not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| GOS yield reached | 47.9 | % | β-galactosidase; source organism not stated | in vitro | substrate concentration, temperature and reaction time not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

## Relationships

- **catalyzes** hydrolysis and transglycosylation toward galactooligosaccharides
- **improves** [[catalytic-efficiency]] (kcat/Km) and GOS yield
- **is-a** glycoside-active enzyme engineered by flexible-region modification, with [[xylanase]]
- **contrasts-with** [[alpha-galactosidase]] (the other galactosidase in the wiki, recorded from a
  different source)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.4.1, p. 7; Table 2, p. 7
