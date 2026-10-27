# Table 4 — khan-2026-water-kefir

**Caption (verbatim):** Table 4 | Overview of main approaches and tools for GEMs analysis to predict collective metabolic capabilities and cooperation potential in microbial communities

**Page:** 10 (PDF page index)
- read_via: visual, text-layer
- read_via notes: Printed sideways. Rebuilt from the rotated text layer keyed on the Tool column, since one Approach and one Description cell span a whole group of tool rows, then checked against the 200 dpi render of page 10.
- tool: see the note above

| Approach | Description | Tool | Implementation | Reference |
|---|---|---|---|---|
| Constraint-based approach (COBRA) | This approach converts GSMNs into mathematical models, also known as GEMs, relying on stoichiometric matrix and constraints, such as mass balance, enzyme capacity, and nutrient availability. This approach is used to quantitatively predict the metabolic ﬂuxes and the interspecies interactions under a deﬁned environmental condition. Commonly used COBRA-based algorithms are ﬂux balance analysis (FBA), dynamic ﬂux balance analysis (dFBA), and ﬂux variability analysis (FVA). However, the COBRA-based approach requires highly accurate GEMs, which are challenging, particularly for less characterised species. Additionally, current COBRA-based tools can only be applied to communities with few members, as the computational demand increases exponentially with the number of members in the community. | COBRA Toolbox | Multiple algorithms available, including FBA, dFBA, FVA etc. speciﬁc | 227 |
| *(printed empty)* | *(printed empty)* | SteadyCom | Plugin for COBRA Toolbox; Generalisation of FBA incorporating growth rates and their time-averaged equality. | 228 |
| *(printed empty)* | *(printed empty)* | Microbiome Modeling Toolbox 2.0 | Plugin for COBRA Toolbox; Predicts microbial interactions and metabolic ﬂuxes from microbiome data. | 229 |
| *(printed empty)* | *(printed empty)* | OptCom | FBA applied to individual species, as well as community-level exchange. | 230 |
| *(printed empty)* | *(printed empty)* | DyMMM | Plugin to COBRA Toolbox; Extension of dFBA algorithm; models small competitive and cross-feeding communities but is unsuitable for large and/ or mutualistic ones. Highly accurate GEMs are required. | 231 |
| *(printed empty)* | *(printed empty)* | DFBAlab | A MATLAB-based implementation of the LP feasibility problem with lexicographic optimization. It scales efﬁciently based on the number of species in the community but requires high-quality GEMs for accuracy. | 232 |
| *(printed empty)* | *(printed empty)* | d-OptCom | A dynamic version of OptCom; predicts metabolic interactions and community composition changes in small, well-characterised communities. | 233 |
| *(printed empty)* | *(printed empty)* | SMETANA | Mixed-integer linear programming; Evaluates possible interspecies interactions between community members via interaction scores for metabolic exchanges. | 234 |
| Graph-based approach | This approach represents GSMNs as graphs, where nodes are metabolites or reactions and edges are their relationships. Two main methods are used under the graph-based approach. Network expansion algorithms determine producible metabolites from a deﬁned set of nutrients, while the network topology methods explore metabolic complementarities. This approach is more robust to incomplete/inaccurate GSMNs and can be applied to complex communities. | MeneTools | Network Expansion tools that predict producible metabolites by a microbial community from a set of compounds, given as growth medium or seeds. Implemented in Metage2Metabo. | 226 |
| *(printed empty)* | *(printed empty)* | NetSeed | Network Topology; A web-based tool also available as open-source Perl module that can identify minimal set of seed compounds required to activate a speciﬁc metabolic pathway. | 235 |
| *(printed empty)* | *(printed empty)* | NetCooperate | Network Topology; A web-based tool designed to predict microbe- microbe and microbe-host interactions and provide insight into their cooperative potential. It can be used for both small and large communities. | 236 |

**Footnotes:** none printed.

**Notes on reading**
- 11 data rows.
- Superscript reference markers are kept inline as printed digits (e.g. `RAST214` is RAST with reference 214), because the table gives no other way to tell a tool's name from its citation.