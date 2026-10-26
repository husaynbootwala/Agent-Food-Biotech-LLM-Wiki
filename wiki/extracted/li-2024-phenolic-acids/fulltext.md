# Full text — li-2024-phenolic-acids

Source file: `08 metabolic engineering phenolic acids.pdf`. Page markers give the 1-based PDF page index. Built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2), then checked and corrected by hand against renders (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

# Recent Advances in Microbial Metabolic Engineering for Production of Natural Phenolic Acids

Jin Li, Xiumin Lu, Xiang Zou, and Bang-Ce Ye*

Cite This: J. Agric. Food Chem. 2024, 72, 4538−4551 Read Online

ACCESS Metrics & More Article Recommendations

## ABSTRACT

Phenolic acids are important natural bioactive compounds with varied physiological functions. They are extensively used in food, pharmaceutical, cosmetic, and other chemical industries and have attractive market prospects. Compared to plant extraction and chemical synthesis, microbial fermentation for phenolic acid production from renewable carbon sources has significant advantages. This review focuses on the structural information, physiological functions, current applications, and biosynthesis pathways of phenolic acids, especially advances in the development of metabolically engineered microbes for the production of phenolic acids. This review provides useful insights concerning phenolic acid production through metabolic engineering of microbial cell factories.

KEYWORDS: phenolic acids, metabolic engineering, shikimate pathway, dynamic regulation

## 1. INTRODUCTION

Phenolic acids, a large group of natural compounds, contain aromatic rings with a carboxyl group and one or more hydroxyl groups attached.1 The compounds, as secondary metabolites of plants and fungi, have been developed as food additives, pharmaceutical components, cosmeceutical ingredients, and flavoring products. The market prospects for phenolic acids continue to grow. For example, the global market for ferulic acid (FA) has consistently grown and is expected to exceed 750 tons by 2025.2 Meanwhile, the global market for these chemicals has increased the demand for production modes that are highly effective, rapid, and safe.

Currently, the main methods of phenolic acid production are direct extraction from natural plants and chemical synthesis. However, the traditional medicinal plants occupy large areas of valuable land resources and have long growth cycles. Other drawbacks include the low yields of trace natural phenolic acid products in plants, toxicity of chemical feedstocks, and environmental pollution caused by the production process. Chemical synthesis is a supplementary approach for phenolic acid production. However, chemical synthesis entails disadvantages, such as the use of toxic organic solvents, requirement for harsh reaction conditions (high pressure and temperature), dependence on petroleum resources, environmental pollution, and concerns regarding safety for human consumption. All these drawbacks have limited the increase in production volume and the safety of production.3 Owing to being equipped with the advantages of a short production cycle, low organic solvent consumption, simple separation and purification, low environmental pollution, ease in of scaling up production, low cost, and reducing the occupation of land resources, the large-scale preparation of the plant-derived compounds in engineered microorganisms represent a promising alternative.4

The advancement of omics technologies, particularly genomics, transcriptomics, and proteomics, has resolved an increasing number of biosynthesis pathways for phenolic acids. The development of microbial cell factories using metabolic engineering and synthetic biology approaches, to produce phenolic acids, has become a research focus. This review provides an overview of the structural information, physiological functions, current applications, and biosynthesis pathways of phenolic acids (Tables 1 and 2). Additionally, it highlights the latest progress in the development of metabolic engineering microorganisms to manufacture phenolic acid production.

## 2. STRUCTURES OF PHENOLIC ACIDS

The unique structural features of a phenolic acid compound include an aromatic ring that forms bonds with a carboxyl group and one or more hydroxyl groups. According to the types of carboxyl groups, the compounds are typically categorized into hydroxyphenylacetic acid, hydroxycinnamic acid, and hydroxybenzoic acid families.5 The most prevalent acids in the hydroxybenzoic acid family are 4-hydroxybenzoic acid (4-HBA), protocatechuic acid (PCA), 3-hydroxybenzoic acid (3-HBA), gallic acid (GA), salicylic acid (SA), vanillic acid (VA), and gentisate. Typical representatives of the hydroxycinnamic acid family are cinnamic acid (CNA), p-coumaric acid (p-CA), caffeic acid (CaA), and FA. The typical phenolic acids of the hydroxyphenylacetic acid family are phenylacetic <!-- page 2 continues this paragraph | read_via: text-layer --> acid (PAA), 4-hydroxyphenylacetic acid (4-HPA), and 3, 4-dihydroxyphenylacetic acid (3, 4-DHPA). Different phenolic acid compounds have different positions and numbers of methoxy and hydroxy groups. For instance, PCA possesses one hydroxyl group on the R3 moiety and another on the R4 site. The chemical and structural characteristics of the phenolic acids are listed in Table 1.

[^fn-1]: Page-1 front matter, printed in the left column below the abstract: © 2024 American Chemical Society. Received: October 19, 2023 Revised: January 23, 2024 Accepted: January 29, 2024 Published: February 20, 2024

<!-- page 2 | read_via: text-layer -->

> **Table 1.** Chemical Structures of Phenolic Acids → `tables/table-1.md`

## 3. ENHANCING THE METABOLIC FLUX OF SHIKIMATE PATHWAY FOR THE PRODUCTION OF PHENOLIC ACIDS

As shown in Figures 1 and 2, the biosynthesis of phenolic acids starts with the shikimate pathway. This pathway, which is widely distributed in plants and microorganisms, is used for the biosynthesis of necessary aromatic compounds. It is necessary to ensure sufficient metabolic flux of the shikimate pathway in the platform strain for phenolic acid production. The strategies for a sufficient and balanced supply of precursors, including phosphoenolpyruvate (PEP) and erythrose-4-phosphate (E4P), are critical for enhancing the metabolic flux of the pathway.

### 3.1. Engineering Precursor PEP Supply Module

As a crucial rate-limiting step in the biosynthesis of aromatic compounds, the effective supply of precursor PEP has been extensively studied. Many strategies have been employed in the construction of cell factories to enhance the precursor PEP supply. Among these strategies, the engineering of a carbohydrate phosphotransferase system (PTS), which consumes almost 50% intracellular PEP as the phosphate donor for glucose absorption and transport in some microbial platforms, including Escherichia coli and Corynebacterium glutamicum, is one of the most powerful methods. To avoid the consumption of PEP, phosphoryl carrier protein (Hpr), enzyme I (EI), and enzyme II A (EIIA) encoded by the ptsH, ptsI, and crr genes, respectively, were disrupted from the genome and adaptive laboratory evolution (ALE) was performed to ensure that the PTS⁻Glucose⁺ strain imported glucose without a PEP donor to achieve fast growth rates in E. coli.6 Endogenous galactose permease (GalP) and a heterologous glucose facilitator (GlF) illustrated the function of glucose transport and phosphorylation, respectively. Meanwhile, GlF exhibited a higher Vmax value compared to GalP. Recombinant PTS⁻Glucose⁺ E. coli W3110 was developed for the production of homoserine by inactivation of the ptsH, ptsI, and crr genes, overexpression of galp, and introduction of glf into the chromosome to accelerate glucose assimilation and improve PEP supply.7 Another promising platform is C. glutamicum, in which glucose transport was controlled by PTS and myo-inositol transporters (IolT1 and IolT2). The transcription levels of genes iolT1 and iolT2 were inhibited by the transcriptional repressor IolR. PTS⁻Glucose⁺ strain P25 was successfully developed by deleting genes ptsI and iolR. The strain P25 showed a similar glucose uptake rate, a 38% increase of PCA production titer, and a 19.1% increase of glucose yield, when compared with the control.8 In another report, the overexpression of iolT1 and deletion of iolR were proved to be beneficial for the production of L-ornithine.9 Owing to some microbial hosts, including Saccharomyces cerevisiae and Pseudomonas, not utilizing PTS for glucose uptake, it is unnecessary to engineer the system.

Apart from PTS engineering, several pathway engineering targets have been manipulated to enhance intracellular PEP levels. One is pyruvate kinase (Pyk), which is responsible for the conversion of PEP to pyruvate. The Pyk encoded by genes pykA and pyk in Pseudomonas putida KT2440 was deleted to generate strains PCA07 and PCA08, respectively. The PCA <!-- page 4 continues this paragraph | read_via: text-layer --> production titer in PCA08 exhibited a 2.7-fold increase after 72 h of shake flask fermentation.10 Another key target is PEP synthetase (PPSA). The PPSA is encoded by ppsA and is responsible for the catalytic formation of PEP. Overexpression of ppsA was shown to enhance the biosynthesis of precursor PEP and increase production of the shikimate pathway products in E. coli.11 Furthermore, phosphoenolpyruvate carboxylase (PPC) is a key enzyme for increasing the intracellular concentration of PEP.12,13 The foregoing highlight the powerful strategies for improving glucose uptake, engineering PTS systems, and pathway engineering, which can effectively increase the availability of the precursor PEP for the overproduction of aromatics.

<!-- page 3 | read_via: text-layer -->

The whole of page 3 is Table 2, printed sideways (rotated 90° anticlockwise). No running text appears on this page.

> **Table 2.** Production of Natural Phenolic Acids in Metabolic Engineering Microbial → `tables/table-2.md`

<!-- page 4 | read_via: text-layer -->

> **Figure 1.** Biosynthesis pathways and regulation mechanism of the phenolic acids of hydroxybenzoic acid family. Abbreviations of compounds: G6P, glucose 6-phosphate; 6PGNL, 6-phosphoglucolactone; 6PGNT, 6-phosphogluconate; F6P, fructose 6-phosphate; X5P, xylulose-5-phosphate; S7P, sedoheptulose-7-phosphate; Ru5P, ribulose-5-phosphate; GAP, glyceraldehyde 3-phosphate; E4P, erythrose-4-phosphate; PEP, phosphoenolpyruvate; DAHP, 3-deoxy-D-arabinoheptulosonate 7-phosphate; DHQ, 3-dehydroquinate; DHS, 3-dehydroshikimate; OAA, oxaloacetate; SHIK, shikimate; CHA, chorismate; PCA, protocatechuic acid; 4-HBA, 4-hydroxybenzoic acid; GA, gallic acid; VA, vanillic acid; p-CA, p-coumaric acid; 4-HBZ, 4-hydroxybenzaldehyde; FA, ferulic acid; ICHO, isochorismate; SA, salicylic acid; 3-HBA, 3-hydroxybenzoic acid; Pyr, pyruvate. Abbreviations of enzymes: GalP, galactose permease; GlF, glucose facilitator; GlK, glucokinase; Hpr, phosphoryl carrier protein; EI, enzyme I; EIIA, enzyme II A; EIIB, enzyme II B; EIIC, enzyme II C; IolT1/T2, myo-inositol transporters; Zwf, G6P dehydrogenase; PgL, lactonase; PhK, phosphoketolase; TKT, transketolase; TAL, transaldolase; Rpe, Ru5P 3-epimerase; RpiAB, pentose phosphate isomerase; AroF/G/H, DHAP synthase; AroB, DHQ synthase; AroD, DHQ dehydratase; AroE, shikimate 5-dehydrogenase; PpsA, phosphoenolpyruvate synthase; Pyk, pyruvate kinases; PpC, phosphoenolpyruvate carboxylase; AroL, shikimate kinase; IPL, isochorismate pyruvate lyase; ICS, isochorismate synthase; CPL, chorismate pyruvate lyase; Hyg5, 3-HBA synthase; Sal, salicylate hydroxylase; PhgABC, p-hydroxybenzoyl-CoA ligase, p-hydroxybenzoyl-CoA hydroxylase, and gentisyl-CoA thioesterase, respectively; PobA, 4-hydroxybenzoate hydroxylase; VanAB, vanillate-O-demethylase; Fcs, ferulyl-CoA synthase; Ech, 4-hydroxycinnamoyl-coenzyme/lyase; Vdh, vanillin dehydrogenase; DSD, 3-dehydroshikimate dehydratase; OMT, O-methyltransferase. The light blue arrows indicate gene deletion and the dark blue dotted line indicates the removal of feedback inhibition, transcriptional repression, and attenuation. → `figures/fig-1.md`

### 3.2. Engineering Precursor E4P Supply Module

E4P is another key precursor. The ample supply of E4P is important to improving the carbon flux for the biosynthesis of phenolic acid production. Enhanced metabolic flux of the pentose phosphate pathway is generally recognized as a general strategy for the availability of E4P. For example, Kogure et al. knocked in an extra copy of the tkt and tal genes, which encode transketolase (TKT) and transaldolase (TAL), respectively, to increase shikimate production in C. glutamicum.14 In addition, the heterologous phosphoketolase (PHK) pathway has been employed to increase the E4P supply in several eukaryotic and prokaryotic cell factories including S. cerevisiae, Yarrowia lipolytica, E. coli, and P. putida.15−19 PHK can divert more glycolytic flux toward E4P formation by splitting fructose-6-phosphate into E4P and acetyl phosphate. To construct a strain capable of producing a high level of p-CA, heterologous PHK and phosphotransacetylase (PTA) were introduced in S. cerevisiae, resulting in >40% improvement in product.16 The results indicate that engineering the endogenous pentose phosphate pathway and introducing an exogenous PHK pathway can improve E4P formation for aromatic amino acid derived compounds, including phenolic acids. In addition, Liu et al. regulated the ratio of E4P to PEP at 0.78 in a tryptophan-producing <!-- page 5 continues this paragraph | read_via: text-layer --> E. coli and generated engineered strain TRP8. TRP8 produced 4.7 g/L tryptophan in batch fermentation, which illustrated a 14.6% increase in comparison with that of control.20 Therefore, the balancing of the supply of intracellular of PEP and E4P also was an effective strategy for biosynthesis in the shikimate pathway.

<!-- page 5 | read_via: text-layer -->

> **Figure 2.** Biosynthesis pathways and regulation mechanism of the phenolic acids of hydroxycinnamic acid and hydroxyphenylacetic acid families. Abbreviations of compounds: CHA, chorismate; PRE, prephenate; 4-HPP, 4-hydroxyphenylpyruvate; 4-HPAA, 4-hydroxyphenylacetaldehyde; 4-HPA, 4-hydroxyphenylacetic acid; 3,4-DHPA, 3,4-dihydroxyphenylacetic acid; L-Tyr, L-tyrosine; p-CA, p-coumaric acid; L-DOPA, 3,4-dihydroxyphenylalanine; CaA, caffeic acid; PP, 3-phenylpyruvic acid; PAAL, phenylacetaldehyde; PAA, phenylacetic acid; PhLA, phenyllactate; L-Phe, L-phenylalanine; CNA, cinnamic acid; FA, ferulic acid; CaA, caffeic acid; L-Trp, L-tryptophan. Abbreviations of enzymes: PheA, chorismate mutase; TyrA, prephenate dehydrogenase; ARO10, phenylpyruvate decarboxylase; FeaB, phenylacetaldehyde dehydrogenase; HpaBC, 4-hydroxyphenylacetic acid 3-hydroxylase; TAL, tyrosine ammonia lyase; 4HPA3H, 4-hydroxyphenylacetate 3-hydroxylase; C3H, 4-coumarate 3-hydroxylase; CYP1992A2, cytochrome P450 monooxygenases; KDC, keto acid decarboxylase; AldH, aldehyde dehydrogenase H; PprA, phenylpyruvate reductase; FldABCI, phenyllactate dehydratase components; TyrB, tyrosine aminotransferase; Aro8, aminotransferase; PAL, phenylalanine ammonia lyase; COMT, caffeic acid O-methyltransferase. The blue dotted line indicates the removal of feedback inhibition, transcriptional repression, and attenuation. → `figures/fig-2.md`

### 3.3. Engineering Shikimate Pathway Regulatory Systems for the Production of Phenolic Acids

Improving metabolic flux through the shikimate biosynthesis module is a general strategy for aromatic phenolic acid production. To meet normal growth needs, microorganisms have developed a sophisticated regulatory system to effectively control enzyme activities for the biosynthesis of aromatic chemicals through transcriptional regulation. Therefore, it is necessary to manipulate the regulatory system to overproduce the aromatic compounds.

Feedback inhibition is the main mechanism regulating the activities of key enzymes in the shikimate pathway. Over approximately 60 years of research, the feedback mechanisms of some key rate-limiting enzymes, including 3-deoxy-D-arabino-heptulosonate 7-phosphate (DAHP) synthase (AroF/G/H), shikimate dehydrogenase (AroE), 3-dehydroquinate synthase (AroB), prephenate dehydrogenase (TyrA), chorismate mutase (PheA), and chorismate pyruvate lyase (CPL), have been elucidated. To alleviate feedback inhibition, numerous feedback-resistant enzyme variants have been developed (Figure 1).21 For instance, AroF/G/H, which are enzymes in the shikimate biosynthesis module initiating the concentration reaction of PEP and E4P, are feedback inhibited by intermediate L-tyrosine, L-phenylalanine, and L-tryptophan, respectively. Some feedback-resistant AroG, including D146N, S180F, and P150L, are widely used to improve the production of aromatic-derived chemicals.20 Heterologous overexpression of a feedback-resistant AroG^S180F in a C. glutamicum strain through multicopy plasmid pCRB237 resulted in an 85% increase in shikimate production.14 In addition, mutant enzymes in the shikimate pathway with deregulated feedback inhibition, including AroB, AroE, CPL, PheA, and TyrA, were developed and showed enhanced catalytic activity.22−25

In addition to the aforementioned feedback inhibition, transcriptional repression and attenuation by regulatory proteins also occur in the shikimate pathway. As key components of transcriptional regulation mechanisms in prokaryotes, the TyrR and TrpR regulatory proteins have a crucial role in the regulation of gene expression. The 513-amino-acid TyrR protein mediates the transcriptional expression of the aroF, aroG, and aroL genes. The 108-amino-acid TrpR protein represses the expression of the trpEDCBA operon and the aroH and aroL genes.21 Therefore, alleviation of the transcriptional repression mediated by TyrR and TrpR is considered an effective strategy to enhance the production of aromatic amino acids. To inhibit transcriptional repression in the shikimate pathway, the IND2 strain with an inactivated TrpR was constructed and showed up to 12.5% increase in the indirubin production in shake flasks.26 The collective data indicate that engineering the regulatory systems of the shikimate pathway through deletion, attenuation, overexpression, and dynamic control is an effective approach for mediating phenolic acid biosynthesis.

## 4. ENGINEERING THE BIOSYNTHESIS PATHWAY FOR PRODUCTION OF THE HYDROXYBENZOIC ACID FAMILY

### 4.1. 4-Hydroxybenzoic Acid (4-HBA)

Owing to the presence of carboxyl and hydroxyl groups on the benzene ring, 4-HBA is considered a typical phenolic acid. 4-HBA has widespread applications because of its various biological <!-- page 6 continues this paragraph | read_via: text-layer --> properties, including antiviral, antioxidative, and antimicrobial properties. Currently, 4-HBA is manufactured by petrochemical methods, which are highly polluting and energy-wasting. In the future, the biotechnological production of 4-HBA via synthetic biology may be a feasible alternative used in the food or pharmaceutical industry. A series of metabolic engineering strategies, including overexpression of CPL and deletion of branched pathways for byproducts phenylalanine, tyrosine, and tryptophan, was used to construct a 4-HBA producing microbial cell factory that enabled production of 12 g/L 4-HBA in E. coli.25 Numerous cell factories for 4-HBA production have been developed on multiple platforms, including P. putida, C. glutamicum, P. taiwanensis, and S. cerevisiae.27−33 Pseudomonas spp. are considered excellent production platforms for industrial applications because of their fast growth rate, simple nutritional requirements, ease of genetic manipulation, and low cellular maintenance.34 P. putida KT2440, a nonpathogenic type strain, was selected as the starting strain to engineer 4-HBA production.27 After disruption of product degradation and precursor competing pathways, overexpression of rate-limiting ubiC and aroG^D146N, and deletion of the repressor-encoding gene hexR in glucose utilization, the strain S6 produced 1.7 g/L 4-HBA in fed-batch fermentation. 4-HBA is toxic to microorganisms. Therefore, selection of a platform that is more tolerant to 4-HBA, optimization of biosynthetic pathways through system metabolic engineering strategies, and an aerobic growth-arrested bioprocess, were performed to enhance the 4-HBA titer to 36.6 g/L and yield to 41% (mol/mol).29 Investigations on the mechanisms of solvent resistance, introduction of heterologous efflux pumps, and use of ALE are innovative engineering strategies that could further increase the production capability of microbial cell factories.

<!-- page 6 | read_via: text-layer -->

### 4.2. Protocatechuic Acid (PCA)

As a major bioactive component in traditional Chinese medicinal plants, PCA has a series of functions, such as broad-spectrum antimicrobial, antioxidant, anti-inflammatory, antiviral, and antitumor effects and broad commercial potential.35,36 Currently, chemical synthesis, direct extraction, and microbial fermentation coexist in PCA production. Microbial fermentation has become the primary mode of PCA production. Currently, the 3-dehydroshikimate (DHS) and 4-hydroxybenzoate (4-HBA) pathways are the two preferred synthesis pathways for PCA production. Through overexpression of CPL and 4-hydroxybenzoate hydroxylase (PobA) encoding genes, Okai et al. first developed a de novo PCA biosynthesis pathway from precursor 4-HBA.37 However, the strain only produced 1.1 g/L PCA. To construct a PCA-overproducing strain, another biosynthesis pathway from the precursor DHS was explored. Heterologous expression of 3-dehydroshikimate dehydratase (DSD) was reportedly more favorable for PCA production, owing to a shorter biosynthetic pathway.38 Multilevel metabolic engineering approaches were developed to increase the titer to 21.7 g/L in a reactor supplemented with the addition of aromatic amino acids using P. putida KT2440, one of most popular industrial platforms.10 However, the addition of exogenous aromatic chemicals increased production costs. Strain PCA3, which utilizes both pathways simultaneously for PCA production, was constructed and demonstrated excellent growth and production performance.39 The titer of 82.7 g/L and a yield of 32.8% (mol/mol) were achieved in growth-arrested cell cultures of strain PCA3, representing the highest PCA production level to date. Moreover, the artificial enzymatic cascades were constructed to biocatalyze L-tyrosine into PCA production, which corresponds to >99% conversion.40 In addition to carbohydrates, aromatic compounds are considered the preferred carbon sources for PCA production. p-CA and FA are renewable compounds that are often present in lignocellulosic feedstock. p-CA and FA are common substrates for value-added chemicals, such as PCA, 4-HPA, cis,cis-muconic acid, and catechol.41−46 An autoregulatory microbial cell factory, KT17, was successfully developed and produced 12.7 g/L PCA from mixed substrates p-CA and FA.47 The industrialization of natural PCA production from carbon sources, such as glucose, has been achieved. However, further developments are needed in metabolic engineering, which efficiently produces chemicals from inexpensive and renewable feedstocks such as lignin, cellulose, chitin, and hemicellulose.

### 4.3. Gallic Acid (GA)

GA is an important ingredient of traditional Chinese medicinal herbs. It is widely used in the pharmaceutical, medicinal, and food industries, with broad market prospects. Because of poor yield and less purity, its chemical synthesis is difficult to apply to commercial-scale production.48 Further studies have revealed that GA and its derivatives are potential therapeutics for coronavirus disease (COVID-19).49 Therefore, the development of an efficient GA biosynthesis process is necessary. Phytoextraction and bioconversion have been the dominant modes of GA production. Rommel and Wrolstad described the acid and alkaline hydrolysis of red raspberry juice for hydroxybenzoic acids.50 Da Costa developed a process for the biological conversion of tannic acid to GA by Aspergillus tamarii.51

However, both of these production approaches are hindered by the limited supply and expense of tannic acid, low yield and efficiency, and environmental pollution. Therefore, it is important to construct efficient microbial cell factories using synthetic biological methods for large-scale GA production from a variety of inexpensive and renewable feedstocks.52 In a previous report, the PobA enzyme (Y385F/T294A) from P. aeruginosa was confirmed to effectively convert PCA to GA. Furthermore, overexpression of aroL, ppsA, tktA, and aroG^fbr introduced via plasmid enhanced the metabolic flux and resulted in 1.3 g/L de novo biosynthesis of GA in shake flasks.53

Recently, P. putida KT2440, a robust microbial platform, was engineered to produce GA.54 This was achieved by analyzing possible metabolic routes, disrupting potential degradation pathways, and expressing a heterologous synthetic operon from crude glycerol during batch fermentation. In additional, lignin-derived substrates, such as FA and p-CA, which are the largest natural reservoirs of renewable aromatic compounds, have been selected as fermentation substrates for GA production.55

### 4.4. Vanillic Acid (VA)

Owing to its antioxidative, neuroprotective, antibacterial, liver protective, and anti-inflammatory properties, VA has been developed as an additive, flavor ingredient, and preservative in the food industry; as a drug with clinically meaningful efficacy in the pharmaceutical industry; and as a chemical intermediate in the chemical synthesis industry.56−60 Additionally, owing to its excellent thermal stability and degradability compared with commercial poly(ethylene terephthalate), VA has been developed for polymer synthesis.61 VA is a precursor for the biosynthesis of vanillin, a major flavoring agent used worldwide, with a a global market demand of approximately 20,000 tons annually.62 The main production process of VA involves extraction from natural plant sources, including dried fruits and sweet basil. However, the low yield cannot meet the <!-- page 7 continues this paragraph | read_via: text-layer --> increased demand.63 The biosynthesis of VA from raw feedstock is a preferred additional approach. Upadhyay et al. selected FA, a lignin-derived compound, as an inexpensive natural feedstock for the biosynthesis of high-value-added VA production.64 After deletion of the vanAB vanillate-O-demethylase (VanAB)-encoding genes, the engineered P. putida KT2440 strain produced VA with yields more than 95 and 87% those of standard FA and corn bran derived FA, respectively. The de novo biosynthesis of VA was established by introducing a codon-optimized O-methyltransferase (OMT)- encoding gene into an E. coli factory.65 VA production was increased to 0.42 g/L through a series of manipulations, including enhancement of metabolic flux, improved regeneration of the S-adenosylmethionine cofactor, and supplementation with methionine as a methyl donor. However, the inefficient catalytic activity of OMT and limited supply of S-adenosylmethionine limit product synthesis. Despite the de novo biosynthesis of VA, its yield has not reached levels relevant for industrialization. Therefore, numerous approaches, including protein engineering, rational and irrational metabolic engineering, and optimization of fermentation, are required for the construction of high-VA-producing strains.

<!-- page 7 | read_via: text-layer -->

### 4.5. Salicylic Acid (SA)

As a key chemical precursor for the synthesis of drugs, including acetylsalicylic acid (aspirin) and lamivudine, the market for SA is global and expanding annually at a rate of 8.6%.66 Currently, chemical synthesis is the predominant method of SA production. Development of alternative biosynthetic approaches is critical. For the biosynthesis of SA, isochorismate synthase and isochorismate pyruvate lyase were introduced and coexpressed in a phenylalanine-overproducing strain. The engineered strain produced 1.2 g/L SA in batch culture.67 To further enhance the manufacturing capacity of engineered cells, strategies that have been explored to enhance the availability of PEP include replacement of the endogenous PTS system and deletion of genes (pykF and pykA) controlling the conversion of PEP, and eliminating the carbon flux competing pathway via deletion of pheA and tyrA. The generated strain produced SA at a titer up to 11.5 g/L, with up to 40% (mol/mol) yield solely from glucose in a 1 L reactor.68 Glycosidation is an efficient method for reducing toxicity and improving solubility. For example, in comparison with vanillin, which significantly affected the growth of S. cerevisiae at 0.5 g/L, vanillin β-D-glucoside showed no effect on biomass up to 25 g/L.69 Salicylate 2-O-β-D-glucoside (SAG), a glycosylated SA, was synthesized by introducing SA glucosyltransferase from Arabidopsis thaliana in an SA-producing strain.66 Finally, 2.5 g/L SAG was biosynthesized concurrently by the coculture.

### 4.6. 3-Hydroxybenzoic Acid (3-HBA)

Benefits of 3-HBA include blood lipid control, antioxidant activity, and stress response desensitization. Moreover, 3-HBA is utilized as a key precursor in the chemical synthesis of industrial chemicals. For the de novo biosynthesis of 3-HBA, the 3-HBA synthase (Hyg5)-encoding gene was codon optimized and utilized to effectively convert chorismate to 3-HBA in an E. coli platform. The resulting strain produced 2.2 g/L 3-HBA after 72 h of batch fermentation.68 Hyg5 has also been introduced into C. glutamicum, another industrial host, for 3-HBA production.30

In comparison with the monoculture system, a microbial coculture composed of engineered multiple microbial cells capable of producing various value-added compounds has many advantages. These included a lower metabolic burden and a more balanced metabolic flux between cell growth and product synthesis. The E. coli−E. coli coculture, including an upstream DHS-overproducing module and a downstream module involved in conversion of DHS to 3-HBA, produced 294 mg/L 3-HBA, which was 5.3-fold higher than that of the monoculture system.70 In general, the biosynthesis of 3-HBA exhibits good industrialization prospects. However, the current understanding of the subject is inadequate and requires more research.

### 4.7. Gentisate

Owing to its antiradical and antioxidant activities, gentisate was developed as an antipyretic analgesic and a pharmaceutical intermediate. The chemical synthesis method was the main strategy for obtaining gentisate for large-scale mass production. Wang et al. constructed a biosynthetic pathway for gentisate by introducing Hyg5 and salicylate hydroxylase into a phenazine-1-carboxamide producing P. chlororaphis P3 strain.71 After 36 h of batch fermentation, the P3-GA4 mutant strain produced 365 mg/L gentisate. The result indicates the attractive potential for further genetic modification of high-gentisate-producing microbial cell factories.

## 5. ENGINEERING THE BIOSYNTHESIS PATHWAY FOR PRODUCTION OF THE HYDROXYCINNAMIC ACID FAMILY

### 5.1. Cinnamic Acid (CNA)

CNA, a typical representative of natural hydroxycinnamic acids in plants, exhibits broad biological activities that include antitumor, antibacterial, and antioxidant activities. CNA has been extensively used in the pharmaceutical, food, and beverage industries.72,73 Currently, two production approaches, direct extraction and chemical synthesis, are used to meet the increasing demand.74 However, environmental pollution, high energy consumption, loss of medicinal plants, and low production yield have interfered with the production progress of CNA.75 Therefore, biosynthesis of CNA by engineered microbes is a promising alternative strategy. Natural CNA is biosynthesized from L-phenylalanine, a primary aromatic amino acid in the shikimate pathway, under catalysis of phenylalanine ammonia lyase (PAL). To achieve biosynthesis of CNA, Bang et al. constructed an efficient expression plasmid containing heterologous PAL from Streptomyces maritimus, which featured catalytic activity under the control of promoter P_trc. The plasmid was electroporated into E. coli YHP05, which abundantly produced L-phenylalanine.74 After fed-batch culturing in a 2 L fermenter in a feeding solution containing casamino acid, the strain produced 6.9 g/L CNA. Via an alternative production pathway, the gene encoding phenyllactate dehydratase, isolated from Clostridium sporogenes, was heterologously expressed for conversion of phenyllactate to CNA at a concentration of 1.7 g/L in E. coli.76 In addition to E. coli, other microbial platforms, such as Streptomyces lividans, P. taiwanensis, C. glutamicum, and P. putida, have been employed for CNA production.77−80 In the case of P. taiwanensis VLB120, rational metabolic pathway engineering strategies, such as enhancement of the expression of rate-limiting enzymes, disruption of competing pathways, relief of feedback inhibition, host tolerance engineering through genome integration of the efflux pump encoding the ttg operon, establishment of de novo biosynthesis via the introduction of PAL from Arabidopsis thaliana, and optimization of the fermentation process, were successfully performed to construct a high-yield strain.78 Finally, the titer of CNA reached 33.5 mM when glycerol was used as the sole carbon source.

<!-- page 8 | read_via: text-layer -->

### 5.2. p-Coumaric Acid (p-CA)

As a natural medicinal ingredient, p-CA is widespread in plants, especially those used in Chinese herbal medicines, such as Hedychium coronarium and Eucommia ulmoides. p-CA is widely used in medical industries, owing to the cardiovascular protective, antidiabetic, antihyperlipidemic, antioxidant, and antiinflammatory effects.81,82 p-CA is also a precursor of value-added aromatic amino acids and derivatives, including naringenin, catechin, anthocyanins, and resveratrol.83 Therefore, engineering of microbial cells for p-CA production is important. For the de novo biosynthesis of p-CA, a tyrosine ammonia lyase (TAL) from Saccharothrix espanaensis, which catalyzes the non-oxidative deamination reaction of tyrosine, was introduced into an E. coli strain. The resulting strain exhibited a titer of 0.97 g/L p-CA production with M9 minimal media in shake flask fermentation.84 The yeast S. cerevisiae, which is highly robust against the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450 oxidases, is an attractive platform for the production of pCA. By combining TAL from Flavobacterium johnsoniae and several strategies, Rodriguez et al. obtained a p-CA strain capable of high production (1.93 g/L).85 In another report, a S. cerevisiae platform strain produced p-CA at a titer of up to 12.5 g/L and yielded up to 154.9 mg/g from glucose.16 The study by Liu et al. laid the foundation for the industrial biosynthesis of p-CA. It illustrated that balancing the availability of the precursors E4P and PEP is a key step in enhancing the biosynthesis of phenolic acid compounds derived via the shikimate pathway.

### 5.3. Caffeic Acid (CaA)

Owing to its various physiological functions, including antioxidant, anticancer, and antivirus properties, CaA, a methylated phenolic acid initially found in traditional Chinese medicinal herbs, has been extensively utilized in the pharmaceutical and food industries.86 Drawbacks of traditional CaA production methods involving extraction from natural plants include low yield, pollution, and hazardous production.87 Large-scale production via engineered microbial fermentation from inexpensive renewable feedstocks presents significant advantages. There are three biosynthesis pathways for CaA production. In the first, the precursor tyrosine is first converted to the intermediate p-CA, as catalyzed by TAL, followed by transformation of the intermediate to CaA, as catalyzed by cytochrome P450 monooxygenase (CYP199A2), 4-hydroxyphenylacetate 3-hydroxylase (4HPA3H), or 4-coumarate 3-hydroxylase (C3H). In the second, CaA is produced from tyrosine via intermediate L-3,4-dihydroxyphenylalanine (L-DOPA). In the third, CaA is obtained via the hydrolysis of caffeoyl-CoA by CoA thioesterases (Figure 2). Among these, the pathway that depends on the p-CA intermediate for CaA production has been fully investigated. CYP199A2 from Rhodopseudomonas palustris, putidaredoxin reductase (Pdr) from P. putida, and palustrisredoxin (Pux) from R. palustris were used for the successful biosynthesis of CaA.88 In another report, the C3H-encoding gene Sam5 from Saccharothrix espanaensis was introduced into a tyrosine overproducing strain, which successfully produced 150 mg/L CaA after batch fermentation.84 In addition, native 4HPA3H encoded by hpaBC in E. coli was characterized for the first time to contain activity toward converting L-Tyr and p-CA into L-DOPA and CaA, respectively. A dual pathway constructed through the overexpression of TAL from R. capsulatus and endogenous 4HPA3H in an E. coli strain generated strain YL-5, which produced 50.2 mg/L CaA after shake flask cultivation.89

Cofactors, such as NADPH and FADH_2, required for numerous intracellular biological reactions, are key compounds for CaA biosynthesis. Therefore, Chen et al. constructed CaA high producing S. cerevisiae RB209HU, which showed a titer of 5.5 g/L via enhancing the supply and recycling of cofactors.90

Recently, engineered strain CA20 was reported to produce 7.9 g/L CaA production in a 5 L fermenter, which was the highest fermentation titer until now.91 Therefore, metabolic pathway and cofactor engineering are efficient strategies to increase the production of CaA in a microbial cell factory.

### 5.4. Ferulic Acid (FA)

FA is an important compound of natural phenolic acids. It is a common constituent in traditional Chinese medicinal herbs and cereal bran. Owing to its remarkable antioxidant activity, FA has been developed as a promising antioxidant with wide applications in the cosmetics industry.84 FA was identified as the only precursor for nature-identical “safe” vanillin production that meets European Union and United States regulatory requirements.92

Currently, the natural extraction of FA from cereal bran is the main production mode of commercial FA. This route of extraction cannot meet the increasing market demand. Thus, microbial biosynthesis of FA from renewable raw materials is a sustainable approach. FA is biosynthesized from precursor CaA, as catalyzed by caffeic acid O-methyltransferase, which consumes one molecule of S-adenosylmethionine (SAM) as a methyl donor. Through introduction of a heterologous tal-sam5-comt expression cassette and overexpression of a methionine kinase, 0.21 g/L FA de novo biosynthesis production was achieved.93 The efficiency of most biological methylation reactions in microbial cells is limited by the low cellular SAM concentration. Increasing the applicability of intracellular SAM is considered the critical rate-limiting step for improving the titer of FA. Liu et al. heterologously expressed betaine−homocysteine methyltransferase to construct a methyl supply system, which achieved a 12.6- and 15.9-fold increases in titer and productivity of FA in an E. coli platform.94 Recently, metabolic engineering strategies, including activation of the SAM cycle through overexpression of the endogenous S-ribosylhomocysteine lyase-encoding gene luxS and S-adenosylhomocysteine nucleosidase-encoding gene mtn, resulting in increased precursor supply, decreased byproduct biosynthesis, and enhanced cofactor regeneration, were performed to improve the titer of FA to 5.1 g/L.95 In general, cofactor engineering, which increases the applicability of intracellular SAM, is a powerful strategy to construct an FA overproducing strain.

## 6. ENGINEERING THE BIOSYNTHESIS PATHWAY FOR PRODUCTION OF THE HYDROXYPHENYLACETIC ACID FAMILY

### 6.1. Phenylacetic Acid (PAA)

PAA is a typical chemical of the hydroxyphenylacetic acid family. Benefits including plant growth promotion, antibacterial, and anticancer activities have spurred the use of PAA in plant protection as a plant auxin in agriculture, in microbial growth inhibition as a pesticide, as an industrial disinfectant, and for tumor cell elimination as an anticancer drug in medicine.96,97 In addition, PAA has been developed as a raw material for the synthesis of high-value chemicals. The hydrolysis reaction of substrates with environmental toxicity and human toxicity, such as benzyl chloride and mandelic acid, under high temperatures, is the main production method of PAA.98 To efficiently produce PAA <!-- page 9 continues this paragraph | read_via: text-layer --> production by biological methods, Zhang et al. introduced heterologous aminotransferase and keto acid decarboxylase (KDC) and overexpressed endogenous aldehyde dehydrogenase H (AldH) to develop a PAA production strain. This platform produced 0.77 g/L PAA from the phenylalanine substrate and achieved a transformation yield up to 94%.99 In another study, whole-cell-based cascade biotransformation (involving a five-enzyme cascade system using L-phenylalanine as the substrate) produced 11.6 g/L PAA, which is the highest titer value recorded to date.100 This study illustrates that new production processes, such as fermentation coupled with biotransformation, are advantageous for the biosynthesis of phenolic acid compounds. Since the PAA production titer cannot meet the demands for industrialization, further metabolic engineering and production process optimization are required to increase the titer.

<!-- page 9 | read_via: text-layer -->

> **Figure 3.** A p-CA and FA concentration autocontrolled device for the improvement of PCA production. Abbreviations: pobA, 4-hydroxybenzoate hydroxylase from P. putida KT2440; vanABopt, codon-optimized vanillate-O-demethylase from Acinetobacter sp. ADP1; hcnK, aromatic acid transporter encoding gene; padR, p-CA responsiveness transcriptional regulator encoding gene. The red arrows indicate gene overexpression, the green font indicates transcriptional activation, and P_rpsh and P_padC represent promoters rpsh and padC, respectively. → `figures/fig-3.md`

### 6.2. 4-Hydroxyphenylacetic Acid (4-HPA)

4-HPA, as a key element of traditional Chinese medicinal herbs, exerts multiple pathophysiological effects, including antimanic, antihypoxia, antiplatelet, and hepatoprotective activities, and has been developed as a drug.101 In addition, 4-HPA is a precursor for the production of commercialized chemicals, including penicillin G, benzoprofen, and atenolol, in the chemical industry. Currently, the main production method of 4-HPA is chemical synthesis from petroleum-based feedstock, including hydroxymandelic acid and phenol, under harsh reaction conditions, for example the use of high-temperature and toxic reagents. For the biosynthesis of 4HPAA from cheap feedstocks, phenylpyruvate decarboxylase (ARO10) from the Ehrlich pathway and phenylacetaldehyde dehydrogenase (FeaB) were fused and expressed into a 3,4-dihydroxyphenylalanine (L-DOPA)-overproducing E. coli strain DOPA-30N to generate a 4HPAA-producing strain. Subsequently, the production was improved to 17.4 g/L through directed evolution by error-prone PCR and dynamic regulation by the Lux and Esa quorum sensing systems.102 The strategies of cofactor engineering were efficient in enhancing the production of 4-HPA. Shen et al. successfully identified yahK, fecE, and pabA as key target genes for improving NADPH and ATP availability for the biosynthesis of 4-HPA.103 Nonrational engineering strategies, such as physical and chemical mutagenesis and adaptive evolution, are considered important additions to rational engineering methods in metabolic engineering. The toxicity of 4-HPA is regarded as the main factor limiting the increase in productivity. To cross the barrier, a series of nonrational strategies, including atmospheric and room temperature plasma mutagenesis, ALE, and genome shuffling were performed to generate mutant strain GS-2-4, which produced up to 25.4 g/L 4-HPA in a 2 L reactor.104 These collective findings indicate that integration of rational and irrational engineering strategies is a promising approach for enhancing 4-HPA production.

### 6.3. 3, 4-Dihydroxyphenylacetic Acid (3, 4-DHPA)

As a plant-derived natural phenolic acid, 3, 4-DHPA has a wide spectrum of biological activities that include scavenging free radicals, conferring resistance to apoptosis, and inhibiting the release of proinflammatory cytokines.105 The pathway for the biosynthesis of 3, 4-DHPA was constructed by introducing 4-HPA 3-hydroxylase (HpaBC) into a 4-HPA producing strain.106 The researchers first constructed the 4-HPA producing strain LXL02 that contained a high copy plasmid pZE-ARO10-FeaB expressing KDC-encoding gene Aro10 and native endogenous gene feaB. After a series of metabolic engineering manipulations, LXL06 produced 1.82 g/L 4-HPA. Finally, by overexpressing a key gene, hpaBC, strain LXL09 was constructed and produced 1.86 g/L 3,4-DHPA production with a yield of 0.17 g/g in shake flasks from mixed carbon sources. Despite advances in 3, 4-DHPA de novo biosynthesis, the final production titer is still too low for industrial applications. Thus, more engineering approaches should be developed to further enhance production efficiency.

## 7. DYNAMIC REGULATION OF THE BIOSYNTHESIS OF PHENOLIC ACIDS

The imbalance of energy and metabolic flux can result in the arrest of microorganism growth, accumulation of toxic metabolic intermediates, and reduction of fermentation yield. These drawbacks limit the use of traditional strategies, such as genetic knockout, knockdown, and overexpression, for metabolic engineering. Dynamic regulatory strategies, including those at the transcriptional, post-transcriptional, translational, and post-translational levels, precisely tune the metabolic flux between cell growth and product synthesis.107−110 This can enhance production performance and has spurred the widespread use of these strategies in establishing intelligent microbial cell factories. A dynamic regulatory circuit that depends on an engineered fatty acid/ acyl-CoA biosensor has been developed. This system <!-- page 10 continues this paragraph | read_via: text-layer --> dynamically activates and inhibits the initiation of key target genes (at transcriptional level) in biosynthesis pathways of biodiesel production, which achieved a 3-fold enhancement in yield.111 Quorum-sensing circuits (QS) are widely used in the construction of dynamic regulatory systems. Gupta et al. created circuit variants using Esa autonomous induction elements from Pantoea stewartii that dynamically controlled the metabolic flux between glycolysis and the shikimate pathway. Consequently, the titer of myo-inositol and glucaric acid illustrated a significant increase, reaching up to 5.5 times and 4 times, respectively.112 Apart from the QS system, numerous regulatory parts, including metabolite-based biosensor,113 thermosensor,114 phase-dependent promoter,115 and CRISPR-dCas9 system,116 were successfully applied in metabolic engineering.

<!-- page 10 | read_via: text-layer -->

> **Figure 4.** A quorum sensing system to improve 4-HPA production. (a) The expression of gene aro10_6D5-TIGR-feaB_2E1 was repressed to prompt a rapid growth during the phase of growth. (b) The expression of gene aro10_6D5-TIGR-feaB_2E1 was turned on during the phase of product synthesis. Abbreviations: aro10, phenylpyruvate decarboxylase encoding gene from Saccharomyces cerevisiae; feaB, phenylacetaldehyde dehydrogenase encoding gene from Escherichia coli; esaR^I70V, transcriptional regulatory protein encoding gene; esaI, signaling molecule 3-oxohexanoyl-homoserine lactone biosynthesis gene. The red arrows indicate gene overexpression, the green font indicates transcriptional activation, the blue flat ended arrow depicts inhibitory effect, and P37, P08, and P_esaR represent promoters. → `figures/fig-4.md`

Phenolic acids are cytotoxic to the growth of the producing strains, which significantly limits large-scale production. By employing dynamic regulatory strategies, the optimal balance between cell growth and production biosynthesis can be achieved through “just-in-time transcription” of key genes. Our lab developed an autoregulatory platform by constructing a high-performance p-CA-responsive biosensor with high fluorescence output and dynamic range to enhance PCA production. As shown in Figure 3, rate-limiting enzymes, including PobA, VanAB, and the transporter HcnK, are dynamically activated in the autoregulatory system responding to the concentrations of mixed substrates p-CA and FA, allowing 12.7 g/L PCA production in a 5 L reactor.47 In another study, an Esa quorum-sensing system from P. stewartii was developed to dynamically control the biosynthesis of 4-HPA in response to cell density, leading to a 46.4% increase in the E. coli platform.102 The fusion gene aro10_6D5-TIGR-feaB_2E1 encoding key rate-limiting enzymes, phenylpyruvate decarboxylase and phenylacetaldehyde dehydrogenase, is under the control of the quorum-sensing system. As illustrated in Figure 4a, the transcriptional repressor EsaR_I70V will repress the expression of gene aro10_6D5-TIGR-feaB_2E1 and prompt a rapid growth during the phase of growth. Once the threshold level of cell density is reached, sufficient 3-oxohexanoyl-homoserine lactone can activate the transcription of the fusion gene by binding to EsaR_I70V, resulting in an efficient product synthesis (Figure 4b). These results demonstrate that dynamic regulation is a powerful tool for enhanced production of phenolic acids. However, there are relatively few reports on the application of dynamic regulation strategies for the biosynthesis of phenolic acids in microbial cell factories. Recently, Wang et al. proposed a concept of “multilevel circuits”, which integrated different tools from DNA, RNA, and protein levels into a regulatory circuit, to avoid the limitations of a single part and achieve more complex functions.117 Therefore, with the development of synthetic biology, the dynamic regulation strategies will be widely used in the construction of microbial cell factories.

## 8. CONCLUSION AND FUTURE PROSPECTS

In this paper, structural information regarding natural phenolic acids has been discussed, in addition to reviewing their current applications and pathways for their biosynthesis via metabolically engineered microorganisms. De novo biosynthesis of phenolic acids from renewable feedstocks through large-scale microbial bioprocessing is expected to alleviate several drawbacks of traditional chemical synthesis and plant extraction, such as low yields, harsh reaction conditions, and environmental pollution. However, several challenges remain to be overcome. First, reflecting the partial or complete lack of information of various biosynthetic pathways, numerous <!-- page 11 continues this paragraph | read_via: text-layer --> phenolic acids and derivatives still cannot be biosynthesized by engineered microbes. The natural biosynthetic pathways of plant-derived natural products should be decoded using omics technologies.118 In addition, artificial pathways of target natural products can be designed using enzyme mining and in silico tools.119 For instance, artificial pathways of plant hemostatic dencichine have been designed and constructed in E. coli platforms. These systems have produced 1.29 g/L dencichine from glycerol through systematic metabolic engineering.120

<!-- page 11 | read_via: text-layer -->

Second, the cytotoxicity of phenolic acids and derivatives toward the growth of the platform microorganisms significantly limits the increased yield during fermentation. A series of strategies, such as the selection of solvent-tolerant microbial hosts, transport of toxic products, conversion of toxic compounds into nontoxic glucoside derivatives, dynamic regulation of metabolic flux, resting cell biocatalysis, and two-phase cultivation processes, can overcome the impact of toxic compounds on cell growth.121−125 Therefore, it is necessary to engineer methods to alleviate cytotoxicity in the host, to enhance the biosynthesis. Third, the production capacities of phenolic-acid-producing strains are typically too low and cannot meet the practical requirements of large-scale industrial production. Nonrational engineering approaches, such as physical and chemical mutagenesis,126 high-throughput screening,127 adaptive evolution,128 and genome shuffling,104 should be further performed to explore new engineered target genes for developing high-productivity strains.

## AUTHOR INFORMATION

### Corresponding Author

Bang-Ce Ye −Laboratory of Biosystems and Microanalysis,

Institute of Engineering Biology and Health, State Key Laboratory of Bioreactor Engineering, East China University of Science and Technology, Shanghai 200237, China;

orcid.org/0000-0002-5555-5359; Phone: 0086-21-64252094; Email: bcye@ecust.edu.cn; Fax: 0086-21-64252094

### Authors

Jin Li −College of Pharmacy and Bioengineering, Chongqing

University of Technology, Chongqing 400054, China Xiumin Lu −College of Pharmacy and Bioengineering,

Chongqing University of Technology, Chongqing 400054, China Xiang Zou −College of Pharmaceutical Sciences, Southwest

University, Chongqing 400715, China; orcid.org/0000-0002-5875-1224

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.jafc.3c07658

### Funding

This work was supported by the youth project of science and technology research program of the Chongqing Education Commission of China (KJQN202301148) and the Scientific Research Foundation of Chongqing University of Technology (2022ZDZ041).

### Notes

The authors declare no competing financial interest.

## REFERENCES

(1) Bialecka-Florjanczyk, E.; Fabiszewska, A.; Zieniuk, B. Phenolic acids derivatives-biotechnological methods of synthesis and bioactivity. Curr. Pharm. Biotechnol. 2019, 19 (14), 1098−1113.

(2) Valanciene, E.; Jonuskiene, I.; Syrpas, M.; Augustiniene, E.; Matulis, P.; Simonavicius, A.; Malys, N. Advances and prospects of phenolic acids production, biorefinery and analysis. Biomol. 2020, 10 (6), 874.

(3) Leonard, W.; Zhang, P.; Ying, D.; Adhikari, B.; Fang, Z. Fermentation transforms the phenolic profiles and bioactivities of plant-based foods. Biotechnol. Adv. 2021, 49, 107763.

(4) Kallscheuer, N.; Classen, T.; Drepper, T.; Marienhagen, J. Production of plant metabolites with applications in the food industry using engineered microorganisms. Curr. Opin. Biotechnol. 2019, 56, 7−17.

(5) Xia, T.; Zhao, C.; Du, P.; Yu, Y.; Zhu, S.; Zheng, Y.; Wang, M. Research progress on classification, extraction, and detection of polyphenols in foods. Food Ferment. Ind. 2019, 45, 231−238.

(6) Floras, N.; Xiao, J.; Berry, A.; Bolivar, F.; Valle, F. Pathway engineering for the production of aromatic compounds in Escherichia coli. Nat. Biotechnol. 1996, 14 (5), 620−623.

(7) Vo, T. M.; Park, S. Metabolic engineering of Escherichia coli W3110 for efficient production of homoserine from glucose. Metab. Eng. 2022, 73, 104−113.

(8) Shin, W.; Lee, D.; Lee, S.; Chun, G.; Choi, S.; Kim, E.; Kim, S. Characterization of a non-phosphotransferase system for cis,cis-muconic acid production in Corynebacterium glutamicum. Biochem. Biophys. Res. Commun. 2018, 499 (2), 279−284.

(9) Zhang, B.; Gao, G.; Chu, X. H.; Ye, B. C. Metabolic engineering of Corynebacterium glutamicum S9114 to enhance the production of L-ornithine driven by glucose and xylose. Bioresour. Technol. 2019, 284, 204−213.

(10) Li, J.; Ye, B. C. Metabolic engineering of Pseudomonas putida KT2440 for high-yield production of protocatechuic acid. Bioresour. Technol. 2021, 319, 124239.

(11) Wang, J.; Shen, X.; Yuan, Q.; Yan, Y. Microbial synthesis of pyrogallol using genetically engineered Escherichia coli. Metab. Eng. 2018, 45, 134−141.

(12) Ling, C.; Peabody, G. L.; Salvachúa, D.; Kim, Y.-M.; Kneucker, C. M.; Calvey, C. H.; Monninger, M. A.; Munoz, N. M.; Poirier, B. C.; Ramirez, K. J.; St. John, P. C.; Woodworth, S. P.; Magnuson, J. K.; Burnum-Johnson, K. E.; Guss, A. M.; Johnson, C. W.; Beckham, G. T. Muconic acid production from glucose and xylose in Pseudomonas putida via evolution and metabolic engineering. Nat. Commun. 2022, 13 (1), 4925.

(13) Johnson, C. W.; Salvachúa, D.; Rorrer, N. A.; Black, B. A.; Vardon, D. R.; St. John, P. C.; Cleveland, N. S.; Dominick, G.; Elmore, J. R.; Grundl, N.; Khanna, P.; Martinez, C. R.; Michener, W. E.; Peterson, D. J.; Ramirez, K. J.; Singh, P.; VanderWall, T. A.; Wilson, A. N.; Yi, X.; Biddy, M. J.; Bomble, Y. J.; Guss, A. M.; Beckham, G. T. Innovative chemicals and materials from bacterial aromatic catabolic pathways. Joule 2019, 3 (6), 1523−1537.

(14) Kogure, T.; Kubota, T.; Suda, M.; Hiraga, K.; Inui, M. Metabolic engineering of Corynebacterium glutamicum for shikimate overproduction by growth-arrested cell reaction. Metab. Eng. 2016, 38, 204−216.

(15) Bergman, A.; Hellgren, J.; Moritz, T.; Siewers, V.; Nielsen, J.; Chen, Y. Heterologous phosphoketolase expression redirects flux towards acetate, perturbs sugar phosphate pools and increases respiratory demand in Saccharomyces cerevisiae. Microb. Cell Fact. 2019, 18 (1), 25.

(16) Liu, Q.; Yu, T.; Li, X.; Chen, Y.; Campbell, K.; Nielsen, J.; Chen, Y. Rewiring carbon metabolism in yeast for high level production of aromatic chemicals. Nat. Commun. 2019, 10 (1), 4976.

(17) Shang, Y.; Zhang, P.; Wei, W.; Li, J.; Ye, B. C. Metabolic engineering for the high-yield production of polydatin in Yarrowia lipolytica. Bioresour. Technol. 2023, 381, 129129.

(18) Bogorad, I. W.; Lin, T. S.; Liao, J. C. Synthetic non-oxidative glycolysis enables complete carbon conservation. Nature. 2013, 502 (7473), 693−7.

(19) Wirth, N. T.; Gurdo, N.; Krink, N.; Vidal-Verdu, A.; Donati, S.; Fernandez-Cabezon, L.; Wulff, T.; Nikel, P. I. A synthetic C2 auxotroph of Pseudomonas putida for evolutionary engineering of alternative sugar catabolic routes. Metab. Eng. 2022, 74, 83.

<!-- page 12 | read_via: text-layer -->

(20) Guo, L.; Ding, S.; Liu, Y.; Gao, C.; Hu, G.; Song, W.; Liu, J.; Chen, X.; Liu, L. Enhancing tryptophan production by balancing precursors in Escherichia coli. Biotechnol. Bioeng. 2022, 119, 983.

(21) Cao, M.; Gao, M.; Suastegui, M.; Mei, Y.; Shao, Z. Building microbial factories for the production of aromatic amino acid pathway derivatives: From commodity chemicals to plant-sourced natural products. Metab. Eng. 2020, 58, 94−132.

(22) Holden, M. J.; Mayhew, M. P.; Gallagher, D. T.; Vilker, V. L. Chorismate lyase: kinetics and engineering for stability. Biochim. Biophys. Acta 2002, 1594, 160−167.

(23) Jha, R. K.; Narayanan, N.; Pandey, N.; Bingen, J. M.; Kern, T. L.; Johnson, C. W.; Strauss, C. E. M.; Beckham, G. T.; Hennelly, S. P.; Dale, T. Sensor-enabled alleviation of product inhibition in chorismate pyruvate-lyase. ACS Synth. Biol. 2019, 8, 775−786.

(24) Wynands, B.; Lenzen, C.; Otto, M.; Koch, F.; Blank, L. M.; Wierckx, N. Metabolic engineering of Pseudomonas taiwanensis VLB120 with minimal genomic modifications for high-yield phenol production. Metab. Eng. 2018, 47, 121−133.

(25) Barker, J. L.; Frost, J. W. Microbial synthesis of p-hydroxybenzoic acid from glucose. Biotechnol. Bioeng. 2001, 76 (4), 376−90.

(26) Du, J.; Yang, D.; Luo, Z. W.; Lee, S. Y. Metabolic engineering of Escherichia coli for the production of indirubin from glucose. J. Biotechnol. 2018, 267, 19−28.

(27) Yu, S.; Plan, M. R.; Winter, G.; Kromer, J. O. Metabolic engineering of Pseudomonas putida KT2440 for the production of para-hydroxy benzoic acid. Front. Bioeng. Biotechnol. 2016, 4, 90.

(28) Verhoef, S.; Ruijssenaars, H. J.; de Bont, J. A.; Wery, J. Bioproduction of p-hydroxybenzoate from renewable feedstock by solvent-tolerant Pseudomonas putida S12. J. Biotechnol. 2007, 132 (1), 49−56.

(29) Kitade, Y.; Hashimoto, R.; Suda, M.; Hiraga, K.; Inui, M. Production of 4-hydroxybenzoic acid by an aerobic growth-arrested bioprocess using metabolically engineered Corynebacterium glutamicum. Appl. Environ. Microbiol. 2018, 84 (6), No. e02587-17.

(30) Kallscheuer, N.; Marienhagen, J. Corynebacterium glutamicum as platform for the production of hydroxybenzoic acids. Microb. Cell Fact. 2018, 17 (1), 70.

(31) Syukur Purwanto, H.; Kang, M. S.; Ferrer, L.; Han, S. S.; Lee, J. Y.; Kim, H. S.; Lee, J. H. Rational engineering of the shikimate and related pathways in Corynebacterium glutamicum for 4-hydroxybenzoate production. J. Biotechnol. 2018, 282, 92−100.

(32) Lenzen, C.; Wynands, B.; Otto, M.; Bolzenius, J.; Mennicken, P.; Blank, L. M.; Wierckx, N. High-yield production of 4hydroxybenzoate from glucose or glycerol by an engineered Pseudomonas taiwanensis VLB120. Front. Bioeng. Biotechnol. 2019, 7, 130.

(33) Kromer, J. O.; Nunez-Bernal, D.; Averesch, N. J.; Hampe, J.; Varela, J.; Varela, C. Production of aromatics in Saccharomyces cerevisiae-a feasibility study. J. Biotechnol. 2013, 163 (2), 184−93.

(34) Wang, S.; Cui, J.; Bilal, M.; Hu, H.; Wang, W.; Zhang, X. Pseudomonas spp. as cell factories (MCFs) for value-added products: from rational design to industrial applications. Crit. Rev. Biotechnol. 2020, 40, 1232−1249.

(35) Antony, F. M.; Wasewar, K. Reactive extraction: a promising approach to separate protocatechuic acid. Environ. Sci. Pollut. Res. Int. 2020, 27, 27345−27357.

(36) Orn, O. E.; Sacchetto, S.; van Niel, E. W. J.; Hatti-Kaul, R. Enhanced protocatechuic acid production from glucose using Pseudomonas putida 3-dehydroshikimate dehydratase expressed in a phenylalanine-overproducing mutant of Escherichia coli. Front. Bioeng. Biotechnol. 2021, 9, 695704.

(37) Okai, N.; Miyoshi, T.; Takeshima, Y.; Kuwahara, H.; Ogino, C.; Kondo, A. Production of protocatechuic acid by Corynebacterium glutamicum expressing chorismate-pyruvate lyase from Escherichia coli. Appl. Microbiol. Biotechnol. 2016, 100 (1), 135−45.

(38) Labib, M.; Gortz, J.; Brusseler, C.; Kallscheuer, N.; Gatgens, J.; Jupke, A.; Marienhagen, J.; Noack, S. Metabolic and process engineering for microbial production of protocatechuate with Corynebacterium glutamicum. Biotechnol. Bioeng. 2021, 118, 4414.

(39) Kogure, T.; Suda, M.; Hiraga, K.; Inui, M. Protocatechuate overproduction by Corynebacterium glutamicum via simultaneous engineering of native and heterologous biosynthetic pathways. Metab. Eng. 2021, 65, 232−242.

(40) Chen, Y.; Wu, P.; Ko, L.-Y.; Kao, T.-Y.; Liu, L.; Zhang, Y.; Yuan, J. High-yielding protocatechuic acid synthesis from L-tyrosine in Escherichia coli. ACS Sustainable Chem. Eng. 2020, 8 (39), 14949− 14954.

(41) Upadhyay, P.; Lali, A. Protocatechuic acid production from lignin-associated phenolics. Prep. Biochem. Biotechnol. 2021, 51, 979.

(42) Nguyen, L. T.; Tran, M. H.; Lee, E. Y. Co-upgrading of ethanol-assisted depolymerized lignin: A new biological lignin valorization approach for the production of protocatechuic acid and polyhydroxyalkanoic acid. Bioresour. Technol. 2021, 338, 125563.

(43) Zhang, R. K.; Tan, Y. S.; Cui, Y. Z.; Xin, X.; Liu, Z. H.; Li, B. Z.; Yuan, Y. J. Lignin valorization for protocatechuic acid production in engineered Saccharomyces cerevisiae. Green. Chem. 2021, 23, 6515− 6526.

(44) Zhao, M.; Tao, Y.; Wu, X.; Xiao, Y. One-pot efficient biosynthesis of 4-hydroxyphenylacetic acid and its analogues from lignin-related p-coumaric and ferulic acids. ACS Sustainable Chem. Eng. 2021, 9 (18), 6400−6409.

(45) Sonoki, T.; Takahashi, K.; Sugita, H.; Hatamura, M.; Azuma, Y.; Sato, T.; et al. Glucose-free cis,cis-muconic acid production via new metabolic designs corresponding to the heterogeneity of lignin. ACS Sustainable Chem. Eng. 2018, 6, 1256−1264.

(46) Upadhyay, P.; Lali, A. Engineered Pseudomonas putida for biosynthesis of catechol from lignin-derived model compounds and biomass hydrolysate. Prep. Biochem. Biotechnol. 2022, 52, 80−88.

(47) Li, J.; Yue, C.; Wei, W.; Shang, Y.; Zhang, P.; Ye, B.-C. Construction of a p-coumaric and ferulic acid auto-regulatory system in Pseudomonas putida KT2440 for protocatechuate production from lignin-derived aromatics. Bioresour. Technol. 2022, 344, 126221.

(48) Kahkeshani, N.; Farzaei, F.; Fotouhi, M.; Alavi, S. S.; Bahramsoltani, R.; Naseri, R.; Momtaz, S.; Abbasabadi, Z.; Rahimi, R.; Farzaei, M. H.; Bishayee, A. Pharmacological effects of gallic acid in health and diseases: A mechanistic review. Iran. J. Basic Med. Sci. 2019, 22 (3), 225−237.

(49) Diniz, L. R. L.; Bezerra Filho, C. d. S. M.; Fielding, B. C.; de Sousa, D. P. Natural antioxidants: A review of studies on human and animal coronavirus. Oxid. Med. Cell. Longev. 2020, 2020, 1−14.

(50) Rommel, A.; Wrolstad, R. E. Influence of acid and base hydrolysis on the phenolic composition of red raspberry juice. J. Agrie. Food Chem. 1993, 41, 1237−1241.

(51) Da Costa, A. Production of tannase and gallic acid by Aspergillus tamarii in submerged and solid state cultures. Afr. J. Biochem. Res. 2013, 7 (10), 197−202.

(52) Kim, H. T.; Kim, J. K.; Cha, H. G.; Kang, M. J.; Lee, H. S.; Khang, T. U.; Yun, E. J.; Lee, D.-H.; Song, B. K.; Park, S. J.; Joo, J. C.; Kim, K. H. Biological valorization of poly(ethylene terephthalate) monomers for upcycling waste PET. ACS Sustainable Chem. Eng. 2019, 7 (24), 19396−19406.

(53) Chen, Z.; Shen, X.; Wang, J.; Wang, J.; Yuan, Q.; Yan, Y. Rational engineering of p-hydroxybenzoate hydroxylase to enable efficient gallic acid synthesis via a novel artificial biosynthetic pathway. Biotechnol. Bioeng. 2017, 114, 2571−2580.

(54) Dias, F. M. S.; Pantoja, R. K.; Gomez, J. G. C.; Silva, L. F. From degrader to producer: reversing the gallic acid metabolism of Pseudomonas putida KT2440. Int. Microbiol 2023, 26, 243−255.

(55) Fu, B.; Xiao, G.; Zhang, Y.; Yuan, J. One-pot bioconversion of lignin-derived substrates into gallic acid. J. Agric. Food Chem. 2021, 69 (38), 11336−11341.

(56) Sindhu, G.; Nishanthi, E.; Sharmila, R. Nephroprotective effect of vanillic acid against cisplatin induced nephrotoxicity in wistar rats: a biochemical and molecular study. Environ. Toxicol. Pharmacol. 2015, 39 (1), 392−404.

<!-- page 13 | read_via: text-layer -->

(57) Vinothiya, K.; Ashokkumar, N. Modulatory effect of vanillic acid on antioxidant status in high fat diet-induced changes in diabetic hypertensive rats. Biomed. Pharmacother. 2017, 87, 640−652.

(58) Salau, V. F.; Erukainure, O. L.; Ibeji, C. U.; Olasehinde, T. A.; Koorbanally, N. A.; Islam, M. S. Vanillin and vanillic acid modulate antioxidant defense system via amelioration of metabolic complications linked to Fe2+-induced brain tissues damage. Metab. Brain Dis. 2020, 35 (5), 727−738.

(59) Ali, W. I.; Al-Abbasy, O. Y.; Younis, S. A. Vanillic acid: an antioxidant used in preventing browning process in pear (Pyruscommunisl.) Juice. Ann. Rom. Soc. Cell Biol. 2021, 25, 5272−5285.

(60) Qian, W.; Fu, Y.; Liu, M.; Wang, T.; Zhang, J.; Yang, M.; Sun, Z.; Li, X.; Li, Y. In vitro antibacterial activity and mechanism of vanillic acid against carbapenem-resistant Enterobacter cloacae. Antibiotics 2019, 8 (4), 220.

(61) Zhang, S.; Cheng, Z.; Zeng, S.; Li, G.; Xiong, J.; Ding, L.; Gauthier, M. Synthesis and characterization of renewable polyesters based on vanillic acid. J. Appl. Polym. Sci. 2020, 137 (39), No. 49189.

(62) Liu, Y.; Sun, L.; Huo, Y.-X.; Guo, S. Strategies for improving the production of bio-based vanillin. Microb. Cell Fact. 2023, 22 (1), 147.

(63) Kaur, J.; Gulati, M.; Singh, S. K.; Kuppusamy, G.; Kapoor, B.; Mishra, V.; Gupta, S.; Arshad, M. F.; Porwal, O.; Jha, N. K.; Chaitanya, M. V. N. L.; Chellappan, D. K.; Gupta, G.; Gupta, P. K.; Dua, K.; Khursheed, R.; Awasthi, A.; Corrie, L. Discovering multifaceted role of vanillic acid beyond flavours: Nutraceutical and therapeutic potential. Trends Food Sci. Technol. 2022, 122, 187−200.

(64) Upadhyay, P.; Singh, N. K.; Tupe, R.; Odenath, A.; Lali, A. Biotransformation of corn bran derived ferulic acid to vanillic acid using engineered Pseudomonas putida KT2440. Prep. Biochem. Biotechnol. 2020, 50 (4), 341−348.

(65) Kunjapur, A. M.; Hyun, J. C.; Prather, K. L. J. Deregulation of S-adenosylmethionine biosynthesis and regeneration improves methylation in the E. coli de novo vanillin biosynthesis pathway. Microb. Cell Fact. 2016, 15, 61.

(66) Ahmadi, M. K.; Fang, L.; Moscatello, N.; Pfeifer, B. A. E. coli metabolic engineering for gram scale production of a plant-based anti-inflammatory agent. Metab. Eng. 2016, 38, 382−388.

(67) Lin, Y.; Sun, X.; Yuan, Q.; Yan, Y. Extending shikimate pathway for the production of muconic acid and its precursor salicylic acid in Escherichia coli. Metab. Eng. 2014, 23, 62−9.

(68) Noda, S.; Shirai, T.; Oyama, S.; Kondo, A. Metabolic design of a platform Escherichia coli strain producing various chorismate derivatives. Metab. Eng. 2016, 33, 119−129.

(69) Brochado, A. R.; Matos, C.; Møller, B. L.; Hansen, J.; Mortensen, U. H.; Patil, K. R. Improved vanillin production in baker’s yeast through in silico design. Microb. Cell Fact. 2010, 9, 84.

(70) Zhou, Y.; Li, Z.; Wang, X.; Zhang, H. Establishing microbial cocultures for 3-hydroxybenzoic acid biosynthesis on glycerol. Eng. Life. Sci. 2019, 19 (5), 389−395.

(71) Wang, S.; Fu, C.; Liu, K.; Cui, J.; Hu, H.; Wang, W.; Zhang, X. Engineering a synthetic pathway for gentisate in Pseudomonas Chlororaphis P3. Front. Bioeng. Biotechnol. 2021, 8, 622226.

(72) Sova, M. Antioxidant and antimicrobial activities of cinnamic acid derivatives. Mini. Rev. Med. Chem. 2012, 12 (8), 749−67.

(73) Marchiosi, R.; dos Santos, W. D.; Constantin, R. P.; de Lima, R. B.; Soares, A. R.; Finger-Teixeira, A.; Mota, T. R.; de Oliveira, D. M.; Foletto-Felipe, M. d. P.; Abrahão, J.; Ferrarese-Filho, O. Biosynthesis and metabolic actions of simple phenolic acids in plants. Phytochem. Rev. 2020, 19 (4), 865−906.

(74) Bang, H. B.; Lee, K.; Lee, Y. J.; Jeong, K. J. High-level production of trans-cinnamic acid by fed-batch cultivation of Escherichia coli. Process. Biochem. 2018, 68, 30−36.

(75) Noda, S.; Miyazaki, T.; Miyoshi, T.; Miyake, M.; Okai, N.; Tanaka, T.; Ogino, C.; Kondo, A. Cinnamic acid production using Streptomyces lividans expressing phenylalanine ammonia lyase. J. Ind. Microbiol. Biotechnol. 2011, 38 (5), 643−8.

(76) Masuo, S.; Kobayashi, Y.; Oinuma, K.; Takaya, N. Alternative fermentation pathway of cinnamic acid production via phenyllactic acid. Appl. Microbiol. Biotechnol. 2016, 100 (20), 8701−9.

(77) Molina-Santiago, C.; Cordero, B. F.; Daddaoua, A.; Udaondo, Z.; Manzano, J.; Valdivia, M.; Segura, A.; Ramos, J. L.; Duque, E. Pseudomonas putida as a platform for the synthesis of aromatic compounds. Microbiology 2016, 162 (9), 1535−1543.

(78) Otto, M.; Wynands, B.; Lenzen, C.; Filbig, M.; Blank, L. M.; Wierckx, N. Rational engineering of phenylalanine accumulation in Pseudomonas taiwanensis to enable high-yield production of trans-cinnamate. Front. Bioeng. Biotechnol. 2019, 7, 312.

(79) Nijkamp, K.; van Luijk, N.; de Bont, J. A.; Wery, J. The solvent-tolerant Pseudomonas putida S12 as host for the production of cinnamic acid from glucose. Appl. Microbiol. Biotechnol. 2005, 69 (2), 170−7.

(80) Son, J.; Jang, J. H.; Choi, I. H.; Lim, C. G.; Jeon, E. J.; Bae Bang, H.; Jeong, K. J. Production of trans-cinnamic acid by whole-cell bioconversion from L-phenylalanine in engineered Corynebacterium glutamicum. Microb. Cell Fact. 2021, 20 (1), 145.

(81) Boo, Y. C. p-Coumaric acid as an active ingredient in cosmetics: A review focusing on its antimelanogenic effects. Antioxidants (Basel) 2019, 8 (8), 275.

(82) Nijkamp, K.; Westerhof, R. G. M.; Ballerstedt, H.; de Bont, J. A. M.; Wery, J. Optimization of the solvent-tolerant Pseudomonas putida S12 as host for the production of p-coumarate from glucose. Appl. Microbiol. Biotechnol. 2007, 74 (3), 617−24.

(83) Calero, P.; Jensen, S. I.; Nielsen, A. T. Broad-host-range proUSER vectors enable fast characterization of inducible promoters and optimization of p-coumaric acid production in Pseudomonas putida KT2440. ACS Synth. Biol. 2016, 5 (7), 741−53.

(84) Kang, S.-Y.; Choi, O.; Lee, J. K.; Hwang, B. Y.; Uhm, T.-B.; Hong, Y.-S. Artificial biosynthesis of phenylpropanoic acids in a tyrosine overproducing Escherichia coli strain. Microb. Cell Fact. 2012, 11, 153.

(85) Rodriguez, A.; Kildegaard, K. R.; Li, M.; Borodina, I.; Nielsen, J. Establishment of a yeast platform strain for production of p-coumaric acid through metabolic engineering of aromatic amino acid biosynthesis. Metab. Eng. 2015, 31, 181−8.

(86) Hernández-Chávez, G.; Martinez, A.; Gosset, G. Metabolic engineering strategies for caffeic acid production in Escherichia coli. Electron. J. Biotechnol. 2019, 38, 19−26.

(87) Li, Y.; Mao, J.; Liu, Q.; Song, X.; Wu, Y.; Cai, M.; Xu, H.; Qiao, M. De novo biosynthesis of caffeic acid from glucose by engineered Saccharomyces cerevisiae. ACS Synth. Biol. 2020, 9 (4), 756−765.

(88) Furuya, T.; Kino, K. Regioselective oxidation of indole and quinolinecarboxylic acids by cytochrome P450 CYP199A2. Appl. Microbiol. Biotechnol. 2010, 85 (6), 1861−8.

(89) Lin, Y.; Yan, Y. Biosynthesis of caffeic acid in Escherichia coli using its endogenous hydroxylase complex. Microb. Cell Fact. 2012, 11, 42.

(90) Chen, R.; Gao, J.; Yu, W.; Chen, X.; Zhai, X.; Chen, Y.; Zhang, L.; Zhou, Y. J. Engineering cofactor supply and recycling to drive phenolic acid biosynthesis in yeast. Nat. Chem. Biol. 2022, 18 (5), 520−529.

(91) Wang, L.; Li, N.; Yu, S.; Zhou, J. Enhancing caffeic acid production in Escherichia coli by engineering the biosynthesis pathway and transporter. Bioresour. Technol. 2023, 368, 128320.

(92) Banerjee, G.; Chattopadhyay, P. Vanillin biotechnology: the perspectives and future. J. Sci. Food. Agric. 2019, 99 (2), 499−506.

(93) Lv, H.; Zhang, Y.; Shao, J.; Liu, H.; Wang, Y. Ferulic acid production by metabolically engineered Escherichia coli. Bioresour. Bioprocess. 2021, 8, 70.

(94) Liu, Q.; Lin, B.; Tao, Y. Improved methylation in E. coli via an efficient methyl supply system driven by betaine. Metab. Eng. 2022, 72, 46−55.

(95) Zhou, Z.; Zhang, X.; Wu, J.; Li, X.; Li, W.; Sun, X.; Wang, J.; Yan, Y.; Shen, X.; Yuan, Q. Targeting cofactors regeneration in methylation and hydroxylation for high level production of ferulic acid. Metab. Eng. 2022, 73, 247−255.

<!-- page 14 | read_via: text-layer -->

(96) Cook, S. D. An historical review of phenylacetic acid. Plant. Cell. Physiol. 2019, 60 (2), 243−254.

(97) Mihal’, M.; Červeňanský́, I.; Markoš, J. Production of phenylacetic acid from L-phenylalanine in dual reactor membrane hybrid system. Chem. Eng. Process. 2016, 110, 114−122.

(98) Oelschlagel, M.; Heiland, C.; Schlomann, M.; Tischler, D. Production of a recombinant membrane protein in an Escherichia coli strain for the whole cell biosynthesis of phenylacetic acids. Biotechnol. Rep. 2015, 7, 38−43.

(99) Zhang, L.; Liu, Q.; Pan, H.; Li, X.; Guo, D. Metabolic engineering of Escherichia coli to high efficient synthesis phenylacetic acid from phenylalanine. AMB Express 2017, 7 (1), 105.

(100) Sekar, B. S.; Li, X.; Li, Z. Bioproduction of natural phenethyl acetate, phenylacetic acid, ethyl phenylacetate, and phenethyl phenylacetate from renewable feedstock. ChemSusChem 2022, 15 (9), No. e202102645.

(101) Liu, Y.; Shi, C.; Zhang, G.; Zhan, H.; Liu, B.; Li, C.; Wang, L.; Wang, H.; Wang, J. Antimicrobial mechanism of 4-hydroxyphenylacetic acid on Listeria monocytogenes membrane and virulence. Biochem. Biophys. Res. Commun. 2021, 572, 145−150.

(102) Shen, Y. P.; Fong, L. S.; Yan, Z. B.; Liu, J. Z. Combining directed evolution of pathway enzymes and dynamic pathway regulation using a quorum-sensing circuit to improve the production of 4-hydroxyphenylacetic acid in Escherichia coli. Biotechnol. Biofuels 2019, 12, 94.

(103) Shen, Y. P.; Liao, Y. L.; Lu, Q.; He, X.; Yan, Z. B.; Liu, J. Z. ATP and NADPH engineering of Escherichia coli to improve the production of 4-hydroxyphenylacetic acid using CRISPRi. Biotechnol. Biofuels 2021, 14 (1), 100.

(104) Shen, Y. P.; Pan, Y.; Niu, F. X.; Liao, Y. L.; Huang, M.; Liu, J. Z. Biosensor-assisted evolution for high-level production of 4hydroxyphenylacetic acid in Escherichia coli. Metab. Eng. 2022, 70, 1−11.

(105) Tang, Y.; Nakashima, S.; Saiki, S.; Myoi, Y.; Abe, N.; Kuwazuru, S.; Zhu, B.; Ashida, H.; Murata, Y.; Nakamura, Y. 3,4-Dihydroxyphenylacetic acid is a predominant biologically-active catabolite of quercetin glycosides. Food Res. Int. 2016, 89, 716−723.

(106) Li, X.; Shen, X.; Wang, J.; Ri, H. I.; Mi, C. Y.; Yan, Y.; Sun, X.; Yuan, Q. Efficient biosynthesis of 3, 4-dihydroxyphenylacetic acid in Escherichia coli. J. Biotechnol. 2019, 294, 14−18.

(107) Gao, C.; Xu, P.; Ye, C.; Chen, X.; Liu, L. Genetic circuit-assisted smart microbial engineering. Trends. Microbiol. 2019, 27 (12), 1011−1024.

(108) Han, Y.; Zhang, F. Control strategies to manage trade-offs during microbial production. Curr. Opin. Biotechnol. 2020, 66, 158− 164.

(109) Cameron, D. E.; Collins, J. J. Tunable protein degradation in bacteria. Nat. Biotechnol. 2014, 32 (12), 1276−1281.

(110) Shen, X.; Wang, J.; Li, C.; Yuan, Q.; Yan, Y. Dynamic gene expression engineering as a tool in pathway engineering. Curr. Opin. Biotechnol. 2019, 59, 122−129.

(111) Zhang, F.; Carothers, J. M.; Keasling, J. D. Design of a dynamic sensor-regulator system for production of chemicals and fuels derived from fatty acids. Nat. Biotechnol. 2012, 30 (4), 354−9.

(112) Gupta, A.; Reizman, I. M.; Reisch, C. R.; Prather, K. L. Dynamic regulation of metabolic flux in engineered bacteria using a pathway-independent quorum-sensing circuit. Nat. Biotechnol. 2017, 35 (3), 273−279.

(113) Jiang, S.; Wang, R.; Wang, D.; Zhao, C.; Ma, Q.; Wu, H.; Xie, X. Metabolic reprogramming and biosensor-assisted mutagenesis screening for high-level production of L-arginine in Escherichia coli. Metab. Eng. 2023, 76, 146−157.

(114) Yu, W.; Jin, K.; Wu, Y.; Zhang, Q.; Liu, Y.; Li, J.; Du, G.; Chen, J.; Lv, X.; Ledesma-Amaro, R.; Liu, L. A pathway independent multi-modular ordered control system based on thermosensors and CRISPRi improves bioproduction in Bacillus subtilis. Nucleic Acids Res. 2022, 50, 6587.

(115) Li, Z.; Gao, C.; Ye, C.; Guo, L.; Liu, J.; Chen, X.; Song, W.; Wu, J.; Liu, L. Systems engineering of Escherichia coli for high-level shikimate production. Metab. Eng. 2023, 75, 1.

(116) Van Hove, B.; De Wannemaeker, L.; Missiaen, I.; Maertens, J.; De Mey, M. Taming CRISPRi: Dynamic range tuning through guide RNA diversion. N. Biotechnol. 2023, 77, 50−57.

(117) Gao, Y.; Wang, L.; Wang, B. Customizing cellular signal processing by synthetic multi-level regulatory circuits. Nat. Commun. 2023, 14 (1), 8415.

(118) Fu, R.; Zhang, P.; Jin, G.; Wang, L.; Qi, S.; Cao, Y.; Martin, C.; Zhang, Y. Versatility in acyltransferase activity completes chicoric acid biosynthesis in purple coneflower. Nat. Commun. 2021, 12 (1), 1563.

(119) Hafner, J.; Payne, J.; MohammadiPeyhani, H.; Hatzimanikatis, V.; Smolke, C. A computational workflow for the expansion of heterologous biosynthetic pathways to natural product derivatives. Nat. Commun. 2021, 12 (1), 1760.

(120) Li, W.; Zhou, Z.; Li, X.; Ma, L.; Guan, Q.; Zheng, G.; Liang, H.; Yan, Y.; Shen, X.; Wang, J.; Sun, X.; Yuan, Q. Biosynthesis of plant hemostatic dencichine in Escherichia coli. Nat. Commun. 2022, 13 (1), 5492.

(121) Luo, Z. W.; Cho, J. S.; Lee, S. Y. Microbial production of methyl anthranilate, a grape flavor compound. Proc. Natl. Acad. Sci. U. S. A. 2019, 116 (22), 10749−10756.

(122) Calero, P.; Jensen, S. I.; Bojanovic, K.; Lennen, R. M.; Koza, A.; Nielsen, A. T. Genome-wide identification of tolerance mechanisms toward p-coumaric acid in Pseudomonas putida. Biotechnol. Bioeng. 2018, 115 (3), 762−774.

(123) Jimenez-Bonilla, P.; Zhang, J.; Wang, Y.; Blersch, D.; de-Bashan, L. E.; Guo, L.; Wang, Y. Enhancing the tolerance of Clostridium saccharoperbutylacetonicum to lignocellulosic-biomass-derived inhibitors for efficient biobutanol production by overexpressing efflux pumps genes from Pseudomonas putida. Bioresour. Technol. 2020, 312, 123532.

(124) Gomez-Alvarez, H.; Iturbe, P.; Rivero-Buceta, V.; Mines, P.; Bugg, T. D. H.; Nogales, J.; Diaz, E. Bioconversion of lignin-derived aromatics into the building block pyridine 2,4-dicarboxylic acid by engineering recombinant Pseudomonas putida strains. Bioresour. Technol. 2022, 346, 126638.

(125) Xu, P. Production of chemicals using dynamic control of metabolic fluxes. Curr. Opin. Biotechnol. 2018, 53, 12−19.

(126) Qian, X.; Xin, K.; Zhang, L.; Zhou, J.; Xu, A.; Dong, W.; Jiang, M. Integration of ARTP mutation and adaptive laboratory evolution to reveal 1,4-butanediol degradation in Pseudomonas putida KT2440. Microbiol. Spectrum 2023, 11 (3), No. e04988-22.

(127) Zeng, W.; Guo, L.; Xu, S.; Chen, J.; Zhou, J. High-throughput screening technology in industrial biotechnology. Trends. Biotechnol. 2020, 38 (8), 888−906.

(128) Schada von Borzyskowski, L.; Schulz-Mirbach, H.; Troncoso Castellanos, M.; Severi, F.; Gomez-Coronado, P. A.; Paczia, N.; Glatter, T.; Bar-Even, A.; Lindner, S. N.; Erb, T. J. Implementation of the beta-hydroxyaspartate cycle increases growth performance of Pseudomonas putida on the PET monomer ethylene glycol. Metab. Eng. 2023, 76, 97−109.
