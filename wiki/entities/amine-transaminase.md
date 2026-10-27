---
title: "Amine transaminase"
type: entity
category: enzyme
aliases: ["AtATA", "BmATA", "α-amine transaminase"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design, ML-guided engineering]
created: 2026-10-25
updated: 2026-10-26
---

# Amine transaminase

**Definition:** The enzyme family behind two of the review's seventeen Table 2 cases: AtATA, tuned by
coevolutionary analysis to "break the trade-off between activity toward bulky substrates and structural
stability", and BmATA, whose conversion rate was raised "from 4% to 95%" by ML-guided site selection and
disulfide design ([[shi-2026-ai-enzyme-engineering]] §3.4.2, pp. 7–8; Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated for either case; the enzymes are designated AtATA and BmATA (§3.4.2, pp. 7–8; Table 2, p. 7) |
| Mutations | not stated as residues. For AtATA the targets are "residues that naturally covary with the active site"; for BmATA, ML-selected sites plus an engineered disulfide bond (§3.4.2, pp. 7–8; Table 2, p. 7) |
| Screening or selection method | AtATA: coevolutionary analysis of residue covariation. BmATA: "ML-guided site selection and disulfide bond design" (§3.4.2, pp. 7–8; Table 2, p. 7) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | AtATA: "improved robustness and activity toward bulky ketones", no value given. BmATA: "conversion rate increased from 4% to 95% (20 mM substrate)" (Table 2, p. 7) |
| Approach combination | the two cases combine differently: AtATA uses evolutionary covariation to reach second-shell and electronic effects, BmATA pairs ML site selection with a structural stabiliser (a disulfide bond) (§3.4.2, pp. 7–8; Table 2, p. 7) |
| Source wording | "Cao et al. employed coevolutionary analysis for alpha-Amine Transaminase (AtATA). By identifying residues that naturally covary with the active site, they optimized the electronic microenvironment and second-shell interactions." (§3.4.2, pp. 7–8) |
| Classification rationale | `Semi-rational design` for AtATA, where coevolution narrows a structure-guided choice of positions; `ML-guided engineering` for BmATA, where Table 2 names ML as the site-selection method (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.2, pp. 7–8; Table 2, p. 7)

- **AtATA is the review's counterweight to pure geometry.** It is introduced with "Conversely" against
  the pocket-reshaping of [[ene-reductase]]: this "“evolution-informed” design allowed them to break the
  trade-off between activity toward bulky substrates and structural stability, capturing interactions
  often missed by purely geometric models" (§3.4.2, pp. 7–8).
- **What was optimised was the electronic environment**, not the cavity shape: "they optimized the
  electronic microenvironment and second-shell interactions" (§3.4.2, pp. 7–8).
- **BmATA carries the review's largest conversion gain**, from 4 % to 95 % at 20 mM substrate, and is
  the only Table 2 row that states a substrate concentration (Table 2, p. 7; ingest observation).
- **Neither application is a food process:** AtATA makes (R)-(+)-1(1- naphthyl)ethylamine and BmATA an
  Alzheimer's drug precursor (Table 2, p. 7). The relevance to this wiki is methodological — both are
  cases of the [[stability-activity-tradeoff]] being broken (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| AtATA (engineered) | not stated; positions chosen by coevolutionary covariation with the active site | α-amine transaminase AtATA | Semi-rational design | improved robustness and activity toward bulky ketones; no value given | in vitro; conditions not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.2, pp. 7–8; Table 2, p. 7 |
| BmATA (engineered) | not stated; ML-selected sites plus a designed disulfide bond | transaminase BmATA | ML-guided engineering | conversion rate from 4 % to 95 % | in vitro; 20 mM substrate | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Conversion rate of BmATA, before and after engineering | from 4 to 95 | % | transaminase BmATA; source organism not stated | in vitro | 20 mM substrate; temperature, pH and time not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

AtATA's improvement is reported without a number (Table 2, p. 7) (ingest observation).

## Relationships

- **is-a** example of [[active-site-engineering]] reached through evolutionary covariation (AtATA)
- **improves** activity toward bulky substrates while retaining stability — see
  [[stability-activity-tradeoff]]
- **uses** [[machine-learning]] for site selection (BmATA)
- **contrasts-with** [[ene-reductase]] (geometric pocket reshaping, set against coevolutionary tuning in
  the same section)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.4.2, pp. 7–8; Table 2, p. 7
