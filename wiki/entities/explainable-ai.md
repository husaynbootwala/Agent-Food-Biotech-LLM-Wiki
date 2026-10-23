---
title: "Explainable AI"
type: entity
category: concept
aliases: ["XAI", "eXplainable AI"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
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

## Relationships

- **improves** interpretability of [[artificial-neural-network]], [[random-forest]],
  [[support-vector-machine]]
- **uses** [[genome-scale-metabolic-model]] constraints (in MINN)
- **part-of** the review's agenda for [[machine-learning]] in [[foodomics]] and [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §7.2, pp. 18–19
