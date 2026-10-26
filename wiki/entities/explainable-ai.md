---
title: "Explainable AI"
type: entity
category: concept
aliases: ["XAI", "eXplainable AI"]
sources: [xiao-2025-ml-omics, shi-2026-ai-enzyme-engineering]
created: 2026-10-22
updated: 2026-10-26
---

# Explainable AI

**Definition:** Techniques that make a model's predictions understandable; the review defines model
interpretability as "the comprehensibility of the prediction logic" and presents eXplainable AI (XAI)
techniques as "vital for bridging the gap between model complexity and practical utility"
([[xiao-2025-ml-omics]] §7.2, p. 18).

## Key Details

### In [[xiao-2025-ml-omics]] (§7.2, pp. 18–19)

- **The problem:** the "'black-box' nature" of DL ([[deep-learning]]) models "limits their credibility and acceptance in practical
  applications"; for shelf-life models it hinders process optimisation, and in nutrigenomics it obscures
  nutrient–gene pathways (p. 18). RF and SVM perform well but "their interpretability remains constrained"
  (p. 18).
- **Post hoc tools:** SHAP (SHapley Additive exPlanations) and LIME (Local Interpretable Model-agnostic
  Explanations) "can estimate feature importance for individual predictions"; in a food spoilage example,
  SHAP could show a decision driven by CO2 concentration, Lactobacillus curvatus abundance and storage time
  (p. 18). Feature importance analysis can show whether a blood-lipid response is driven by saturated fat, a
  gene polymorphism or gut microbes (p. 18).
- **Inherently interpretable designs:** attention mechanisms; Sparse Concept Bottleneck Models (SparseCBM),
  "although primarily demonstrated in LLMs"; and hybrids such as the Metabolic-Informed Neural Network, which
  adds [[genome-scale-metabolic-model]] constraints to learning (p. 18).
- **Simple models:** "linear regression and decision trees, offer inherent interpretability" (p. 18).
- **Why it matters:** improving interpretability "is not merely a technical exercise; it is a prerequisite for
  building trust, facilitating knowledge discovery, and enabling informed decision-making in real-world
  applications" (pp. 18–19).
- **Biological knowledge:** linking predictions to gene function annotations or metabolic pathways adds
  biological meaning (p. 18; p. 19).

### In [[shi-2026-ai-enzyme-engineering]] (§1, pp. 1–3; §4.6, pp. 9–10; §5.2, p. 11)

- **The complaint, as this review puts it:** "many AI models operate as “black boxes”, providing accurate
  predictions without offering a clear mechanistic understanding of why a specific mutation improves
  performance. This lack of interpretability remains a point of contention between computational
  designers and traditional enzymologists" (§1, pp. 1–3).
- **"Clear-Box" machine learning is the proposed answer:** models "that provide transparent explanations
  for mutation effects, moving beyond simple accuracy to mechanistic understanding" (§5.2, p. 11), and
  the review expects them to become "essential for industrial applications, where understanding the
  structure− function relationship is just as important as the final optimized variant" (§4.6,
  pp. 9–10).
- **The stated industrial reason is regulatory:** "In industrial applications, understanding the causal
  relationship between a mutation and a specific trait (e.g., pH adaptability or solvent tolerance) is
  essential for regulatory compliance and downstream process optimization" (§5.2, p. 11).
- **The proposed route is hybrid:** combining [[molecular-dynamics]] with AI, "using the latter to
  identify key dynamic features that contribute to the stability−activity trade-off" (§5.2, p. 11).

## Relationships

- **improves** interpretability of [[artificial-neural-network]], [[random-forest]],
  [[support-vector-machine]]
- **uses** [[genome-scale-metabolic-model]] constraints (in MINN)
- **part-of** the review's agenda for [[machine-learning]] in [[foodomics]] and [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §7.2, pp. 18–19
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, pp. 1–3; §4.6, pp. 9–10; §5.2, p. 11
