---
title: "Carbonyl reductase"
type: entity
category: enzyme
aliases: ["EaSDR6"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-26
---

# Carbonyl reductase

**Definition:** The enzyme in which the review locates the "weakest link" of the
[[stability-activity-tradeoff]] at "the boundary between rigid scaffolds and flexible loops−the transition
zone", engineered for the chiral synthesis of a Vibegron intermediate
([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the variant is designated EaSDR6 (§3.4.1, p. 7) |
| Mutations | not stated — the review names the targeted region (the transition zone between flexible and rigid regions) but no residue (§3.4.1, p. 7; §2.5, p. 4) |
| Screening or selection method | not stated |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "simultaneously improved thermal stability and asymmetric reduction", reported without a number (Table 2, p. 7); the body text likewise gives "enhanced thermal robustness and catalytic efficiency" with no value (§3.4.1, p. 7) |
| Approach combination | one strategy: identify the flexible−rigid transition zone, then rigidify anchor points within it while leaving the active site's motion intact (§3.4.1, p. 7) |
| Source wording | "Zhang et al. identified the boundary between rigid scaffolds and flexible loops−the transition zone-as the primary “weakest link” in Carbonyl Reductase (EaSDR6)" (§3.4.1, p. 7) |
| Classification rationale | `Semi-rational design`: a structurally defined region rather than a single computed residue is targeted, and no library or selection is reported; Table 2 calls the strategy "transition zone modification (flexible−rigid interface)" (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.5, p. 4; §3.4.1, p. 7; Table 2, p. 7)

- **The engineering target is an interface, not a site.** By targeting the flexible−rigid boundary, "they
  achieved a collaborative improvement where enhanced rigidity at anchor points stabilized the overall
  fold enhanced thermal robustness and catalytic efficiency without compromising the active site's
  “breathing” motion required for the synthesis of the Vibegron intermediate" (§3.4.1, p. 7). The
  sentence is printed with that apparent omission between "fold" and "enhanced" (ingest observation).
- **It is one of the review's two anchors for the dynamics-first argument**, alongside
  [[nattokinase]]: both are offered against "a historical dogma in enzyme engineering suggested that
  thermostability is best achieved through global rigidification" (§3.4.1, p. 7).
- The same case appears earlier as the review's example of "the collaborative improvement of stability
  and activity … for the synthesis of pharmaceutical intermediates" (§2.5, p. 4).
- **No value is attached to either gain** in the body text or in Table 2, which makes this the least
  quantified of the review's seventeen Table 2 cases; several other rows (lipase, halide
  methyltransferase, nitrilase, glucose oxidase, α-amine transaminase) likewise carry no measured value
  (ingest observation).

## Quantitative Data

No numeric result is reported for this enzyme: both the body text and Table 2 describe the improvement
qualitatively (§3.4.1, p. 7; Table 2, p. 7) (ingest observation).

## Relationships

- **is-a** example of the [[stability-activity-tradeoff]] resolved by dynamics rather than rigidification
- **contrasts-with** [[nattokinase]] (the other dynamics-driven case, which relocates flexible regions
  rather than rigidifying a transition zone)
- **uses** [[molecular-dynamics]]-style flexibility analysis to locate the transition zone
- **improves** thermal stability and asymmetric reduction (both unquantified)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.5, p. 4; §3.4.1, p. 7;
  Table 2, p. 7
