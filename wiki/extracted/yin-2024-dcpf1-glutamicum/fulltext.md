# Full text — yin-2024-dcpf1-glutamicum

Source file: `16 rewiring metabolic flux crispr.pdf`. Page markers give the 1-based PDF page index. DRAFT built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2); reading order, headings, captions and hyphenation are mechanical and must be checked (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

### Rewiring Metabolic Flux in Corynebacterium glutamicum Using a CRISPR/dCpf1-Based Bifunctional Regulation System

Lianghong Yin,*,§ Dandan Xi,§ Yuefeng Shen, Nana Ding, Qingsong Shao, Yongchang Qian, and Yu Fang*

Cite This: J. Agric. Food Chem. 2024, 72, 3077−3087 Read Online

ACCESS Metrics & More Article Recommendations * sı Supporting Information

#### ABSTRACT

Corynebacterium glutamicum, a microorganism classified as generally recognized as safe for use in the industrial production of food raw materials and additives, has encountered challenges in achieving widespread adoption and popularization as microbial cell factories. These obstacles arise from the intricate nature of manipulating metabolic flux through conventional methods, such as gene knockout and enzyme overexpression. To address this challenge, we developed a CRISPR/dCpf1-based bifunctional regulation system to bidirectionally regulate the expression of multiple genes in C. glutamicum. Specifically, through fusing various transcription factors to the C-terminus of dCpf1, the resulting dCpf1-SoxS exhibited both CRISPR interference (CRISPRi) and CRISPR activation (CRISPRa) capabilities in C. glutamicum by altering the binding sites of crRNAs. The bifunctional regulation system was used to fine-tune metabolic flux from shikimic acid (SA) and L-serine biosynthesis, resulting in 27-fold and 10-fold increases in SA and L-serine production, respectively, compared to the original strain. These findings highlight the potential of the CRISPR/dCpf1-based bifunctional regulation system in effectively enhancing the yield of target products in C. glutamicum. 

#### KEYWORDS

CRISPR/dCpf1, bifunctional regulation system, shikimic acid, L-serine, Corynebacterium glutamicum

#### 1. INTRODUCTION

Corynebacterium glutamicum, a gram-positive bacterium that is generally recognized as safe by the United States Food and Drug Administration (FDA), has been extensively employed in the industrial fermentation of the production of food-grade amino acids, such as L-glutamate, L-isoleucine, and L-threonine.1 With the advent of omics techniques, encompassing genomics, transcriptomics, proteomics, and metabolomics, the comprehension of the genetic information and metabolic regulation of this microorganism has been significantly accelerated.2,3 C. glutamicum is currently viewed as a promising microbial cell factory owing to two fundamental attributes: (i) free of endotoxins for the biosynthesis of products and (ii) a complete understanding of its genomic repertoire and metabolic pathways.4 Correspondingly, the application of this strain has recently been extended to the production of raw materials for food and drug precursors, such as isobutanol, 4-hydroxyisoleucine (4-HIL), and γ-aminobutyrate (GABA).5−7

Rapid development and implementation of metabolic engineering tools specifically designed for C. glutamicum have occurred.8 A range of shuttle plasmids, promoters, and regulation elements are available to facilitate the overexpression of desired genes in C. glutamicum for strengthening the carbon flux.9−11 Additionally, traditional gene editing methods, such as the Cre/loxP and Red recombination systems, have been utilized to truncate the branch or downstream pathway, promote the supply of precursors, and enhance the synthesis of the target products.12,13 Recently, a class 2 type II-A clustered regularly interspaced short palindromic repeats (CRISPR-Cas9) system from Streptococcus pyogenes has been introduced into C. glutamicum for efficient genome manipulation.14 For instance, an efficient CRISPR/ Cas9-assisted genomic editing system was constructed and applied to delete over 10 genes of C. glutamicum ATCC 13032 with a 95% success rate.15 Another application of Cas9 is the CRISPRi system, based on the dCas9 protein, which lacks cleavage activity but retains DNA binding capacity owing to two mutations of D10A and H840A at RuvC1 and HNH nuclease domains, respectively.16 The CRISPRi system is used to suppress the branch carbon flow and improve the target synthesis ability by adding gene activation functionality.17 <!-- the page-1 copyright stamp was printed between the two halves of this sentence -->

The application of CRISPR systems in biotechnology and biomedicine has expanded significantly.18 Among the various CRISPR systems, Cas9 is the most commonly used effector protein.19 Recently, Cas12a (Cpf1), a novel class 2 type II effector protein, has gained attention for its convenience and efficiency in gene manipulation.20 Cpf1 possesses both DNase and RNase activities, allowing it to process pre-crRNA arrays into mature crRNAs independently and uses crRNA alone as a guide rather than tracrRNA.21 Furthermore, the direct repeat sequence of Cpf1 crRNA(∼20 nt) is much shorter than the handle sequence of Cas9 crRNA (∼60 nt), which makes synthesis and assembly of the Cpf1 crRNA array cheaper and easier.22 Accordingly, the CRISPR/Cpf1 system holds great potential for application in prokaryotic cells, eukaryotic cells, and viruses.23,24 By inactivating specific domains of Cpf1, such as D917A and E1006A in the RuvC domain, the Cpf1 mutant (dCpf1) loses the ability to cut DNA.25 However, it retains its capability to bind target DNA with the guidance of crRNAs, making it suitable for transcriptional regulation and gene interference (CRISPRi). Given the complexity of metabolic pathways and the limitations of plasmid expression in bacteria, the traditional optimization of target gene expression levels through gene knockouts and overexpression is time-consuming and labor-intensive. To overcome the drawbacks of gene knockout in C. glutamicum, CRISPRi has been explored and successfully applied.26,27 However, overexpression using high-copy plasmids or stronger promoters still dominates most efforts to enhance gene expression. The emergence of CRISPR activation (CRISPRa) has resolved this issue and has been successfully applied in Escherichia coli and yeast.28,29 The CRISPRa has also been utilized in Bacillus subtilis and its effectiveness in synthesis pathways of N-acetylglucosamine and study acetoin has been verified.30 Nevertheless, the simultaneous utilization of CRISPRi and CRISPRa for bidirectional gene regulation in C. glutamicum remains unreported. <!-- page 2 continues this paragraph | read_via: text-layer -->

Received: November 15, 2023 Revised: January 18, 2024 Accepted: January 23, 2024 Published: February 2, 2024

<!-- page 2 | read_via: text-layer -->

> **Table 1.** Plasmids Used in This Study → `tables/table-1.md`

In this study, an effective tool has been developed, known as the CRISPR/dCpf1 assisted bifunctional transcriptional regulation system, specifically designed for utilization in C. glutamicum. The C-terminus of dCpf1 was modified by fusing five transcriptional activation domains, thereby adding gene activation functionality. Moreover, the efficiency of transcriptional inhibition by dCpf1 fusions was assessed and validated individually through a dual-fluorescence reporter assay. Among these fusions, the dCpf1-SoxS fusion exhibited remarkable proficiency in the concurrent inhibition and activation of multiple genes. In this proof-of-concept demonstration, the system was implemented in C. glutamicum ATCC 13032 to simultaneously suppress and activate several prominent endogenous genes, thereby enhancing the production of shikimic acid (SA) and L-serine.

<!-- page 3 | read_via: text-layer -->

#### 2. MATERIALS AND METHODS

##### 2.1. Bacterial Strains and Culture Condition

Bacterial strains and plasmids used in this study are listed in Tables 1 and 2. *E. coli* DH5α was used for the plasmid construction.

> **Table 2.** Strains Used in This Study → `tables/table-2.md`

All of the oligonucleotide primers used in this study are listed in Supporting Information Table S1. PrimeSTARHS DNA polymerase and In-Fusion Seamless Cloning Kit were purchased from TaKaRa Biomedical Technology (Beijing, China). Restriction enzymes, T4 Polynucleotide Kinase, and T4 DNA ligase were purchased from Thermo Scientific (USA). ClonExpress MultiS One Step Cloning Kit was purchased from Vazyme Biotech (Nanjing, China). SanPrep Column PCR Product Purification Kit and SanPrep Column DNA Gel Extraction Kit were purchased from Sangon Biotech (Shanghai, China). Primers and sequencing services were provided by Tsingke Biotechnology (Hangzhou, China).

E. coli was cultivated in Luria−Bertani (LB) medium (5 g/L yeast extract, 10 g/L tryptone, and 10 g/L NaCl) at 37 °C. Kanamycin (50 μg/mL) and chloramphenicol (30 μg/mL) were added to the LB medium as required. C. glutamicum strains were cultivated in LBG medium (LB medium supplemented with 5 g/L glucose) at 30 °C. Kanamycin (30 μg/mL) and chloramphenicol (10 μg/mL) were added to the LBG medium as required. Expression of dCpf1 with C. glutamicum was induced with 1 mM IPTG when necessary.

##### 2.2. Plasmid Construction

All crRNAs expression plasmids were constructed by Golden Gate Assembly with BbsI and T4 DNA ligase. The PAM and crRNA sequences used in this study were designed with the online tool (http://www.rgenome.net/cas-designer/). Preordered oligonucleotide primers were first annealed and overlapped and then were added to the Golden Gate Assembly reaction system. Five transcription activators encoded by sigma, omaga, lrp, sigH, and soxS, were selected to respectively fuse with dCpf1 at the C-terminus with a linker (GGTGGCGGTGGAAGC) based on the plasmid pdCpf1-07. The gene soxS was cloned from the E. coli genome, and the other four genes were amplified from the C. glutamicum ATCC 13032 genome. These fragments encoding dCpf1 fusions were further inserted into pdCpf1-07 linearized by BamHI. The whole fragment aroGfbr was obtained by overlapping PCR with two small fragments, which were cloned from the E. coli genome by primers aroGfbr-F/aroG mutation-R and aroG mutation-F/aroGfbr-R respectively. The pcrRNA-02-aroGfbr was constructed by one-step seamless cloning with the whole fragment aroGfbr and pcrRNA-02. Similarly, pcrRNA-02-serAfbr was constructed with pcrRNA-02 and the fragment serAfbr, which was cloned from C. glutamicum by primers serAΔ197-F/serAΔ197-R. The promoter Ptac and terminator TT1T2 that regulated the expression of aroGfbr and serAfbr were cloned from plasmid pJYW-4.

##### 2.3. Determination of Relative Transcriptional Levels

Real-time quantitative PCR (RT-qPCR) was used to determine the efficiency of gene expression. Total RNA was extracted from C. glutamicum cultivated in the logarithmic phase using a Simply P Total RNA Extraction Kit (Bioer Technology, Hangzhou, China). Then, reverse transcription was conducted using a HiScript III first Strand cDNA Synthesis Kit (Vazyme Biotech, Nanjing, China) to form cDNA. The resultant cDNA was treated with a gDNA wiper and used as a template for RT-qPCR analysis. RT-PCR was performed using a ChamQ Universal SYBR qPCR Master Mix Kit (Vazyme Biotech, Nanjing, China) according to kit instructions with the CFX Connect real-time PCR system (Bio-Rad, United States). The 16S rRNA of C. glutamicum was used as an internal reference for normalization.

##### 2.4. Fluorescence Assays

The recombinant C. glutamicum strains were precultured in LBG medium for 12 h and further inoculated into fresh LBG medium supplemented with 1 mM IPTG. After being cultivated at 30 °C and 200 rpm for 24 h, cells were collected and washed once with phosphate buffer (pH 7.4) at 5000g and 4 °C for 10 min, followed by resuspension in phosphate buffer. Green fluorescent protein (GFP) and red fluorescent protein (RFP) fluorescence intensities (GFP: excitation, 490 nm, emission, 530 nm; RFP: excitation, 560 nm, emission, 607 nm) were measured with 96-well opaque plates using a multifunctional microplate reader (Tecan Spark, Switzerland). The phosphate buffer was used as a control for normalization.

##### 2.5. SA and L-serine Production

For SA production, C. glutamicum strains were first cultivated in seed activation medium (25 g/L glucose, 30 g/L corn steep liquor, 0.5 g/L KH2PO4, 1.25 g/L urea, 0.5 g/L (NH4)2SO4, 1 g/L MgSO4·7H2O, pH 7.0) at 30 °C for 18 h, and then transferred into fermentation medium I (120 g/L glucose, 15 g/L corn steep liquor, 1 g/L yeast extract, 40 g/L (NH4)2SO4, 0.5 g/L K2HPO4·3H2O, 0.5 g/L KH2PO4, 0.5 g/L MgSO4·7H2O, 0.02 g/L FeSO4·7H2O, 0.02 g/L MnSO4·4H2O, 50 μg biotin, 200 μg thiamine, 20 g/L CaCO3, pH 7.2) for the initial OD~562~ = 1.0. The cells were cultured at 30 °C for 72 h with 200 rpm shaking. SA production was carried out in 500 mL flasks with baffles at 30 °C and 200 rpm in fermentation medium I containing 1 mM IPTG, 30 mg/L kanamycin, and 5 mg/L chloramphenicol. The byproduct organic acid accumulation was detected the same as SA.

For L-serine production, C. glutamicum strains were first cultivated in seed activation medium at 30 °C for 18 h and then transferred into fermentation medium II (100 g/L glucose, 20 g/L corn steep liquor, 1 g/L yeast extract, 20 g/L (NH4)2SO4, 0.1 g/L K2HPO4·3H2O, 0.5 g/ L KH2PO4, 1 g/L MgSO4·7H2O, 0.01 g/L FeSO4·7H2O, 0.01 g/L MnSO4·4H2O, 50 μg/L biotin, 200 μg/L thiamine, 20 g/L CaCO3, pH 7.2) for the initial OD~562~ = 1.8. The cells were cultured at 30 °C for 72 h with 200 rpm shaking. L-serine production was carried out in 500 mL flasks with baffles at 30 °C and 200 rpm in fermentation medium II containing 1 mM IPTG, 30 mg/L kanamycin, and 5 mg/L chloramphenicol. The byproduct amino acid accumulation was detected the same as L-serine.

##### 2.6. Cell Growth and Metabolite Analysis

Samples were collected every 12 h to monitor cell growth and product accumulation. The biomass of fermentation samples at different time points was achieved by measuring OD~562~ using a spectrophotometer (UV-1900, Shimadzu, Japan). The dry cell weight (DCW) per liter was calculated according to an experimentally determined formula: DCW = 0.6495 × OD~562~−2.7925.31 After centrifugation at 13,000g for 15 min, the supernatant was taken to quantify extracellular metabolites (SA and other organic acids) and residual glucose. For SA, the supernatant was analyzed using a Waters e2695 Empower system on an Aminex HPX-87H (300 mm × 7.8 mm; 9 μm; Bio-Rad, USA). For L-serine, after centrifugation at 13,000g for 15 min, the supernatant treated with trichloroacetic acid was transferred into a new centrifugal tube for derivatization. The derivatization reagent consists of 0.1 mL 0.1 g/mL OPA (o-Phthalaldehyde) methanol solution, 0.9 mL 0.4 N boric acid buffer (pH 10.4), and 0.01 mL 3-MPA (3-Mercaptopropionic acid), which were mixed and stored at −20 °C. The samples were filtered with a 0.22 μm filter membrane, and subsequently mixed with the derivatization reagent at a ratio of 1:5 for 15 min. Pretreated samples were analyzed using a Waters <!-- page 4 continues this paragraph | read_via: text-layer --> e2695 Empower system on an ODS-2HYPERSIL C18 column (250 mm × 4.0 mm, Thermo Scientific, USA).32

<!-- page 4 | read_via: text-layer -->

> **Figure 1.** Construction and evaluation of CRISPRa system. (a) The dCpf1 expression cassette in the plasmids pdCpf1-07 was substituted by dCpf1 fusions, yielding a set of plasmids pdCpf1-07-fusion. (b) Schematic diagram of GFP gene activation mediated by the fusion of dCpf1 with transcription activators. A gene cassette encoding GFP with constitutive expression was integrated into C. glutamicum ATCC 13032 genome for gene expression quantification. TAs, transcription activators. (c) Determination of transcriptional activation efficiency mediated by various dCpf1 fusions. The GFP fluorescence values and the relative transcriptional levels were monitored to evaluate the transcriptional activation efficiency of dCpf1 fusions. The host strain that containing only pcrRNA-gfp (G3) was used as the control. The PC group (positive control) is an unmodified pdCpf1.07 plasmid. TTS, transcription start site (TSS). (d) The influence of different crRNA binding sites on the SoxS fusion plasmid to the activation efficiency of CRISPRa, plasmid pcrRNA-02 was used as control. Six crRNAs targeting 61−132 bp upstream TSS of the promoter F11 were designed. All data were the average of three independent studies with standard deviations. The ** indicate p < 0.01 relative to the control strain. → `figures/fig-1.md`

#### 3. RESULTS AND DISCUSSION

##### 3.1. Construction and Evaluation of the CRISPRa System by Fusing Five Activators with dCpf1

The CRISPRa gene activation regulation underwent a transformation from the dCpf1-based CRISPRi gene repression system. In this system, the inactive form of dCpf1, expressed by plasmid pdCpf1-07, was designed to bind the template strand of the target gene on the C. glutamicum genome with the guidance of crRNAs encoded by plasmid pcrRNA. In order to construct pdCpf1-07-fusion plasmids, a total of five potential activator proteins were utilized. These proteins consist of transcription factors SigH and Lrp from C. glutamicum, SoxS from E. coli, as well as RNA polymerase subunits Sigma and Omega of C. glutamicum. The potential of these candidate activator proteins to facilitate transcriptional activation has been demonstrated in other organisms such as E. coli and B. subtilis,29,30,33 each of them were separately fused to the C-terminus of dCpf1 using a flexible protein linker GGGGS (Figure 1a). The gene transcriptional activation capabilities of the aforementioned fusions were further assessed and verified in C. glutamicum by employing constitutively expressed GFP. In the previous study, a genetically modified strain of C. glutamicum ATCC 13032::rfp::gfp was created.14 This strain contains a GFP expression cassette inserted downstream of the lysA gene of C. glutamicum ATCC 13032 and a RFP expression cassette inserted upstream of the idhA gene on the genome of C. glutamicum ATCC 13032. Transcription of these two fluorescent protein genes is controlled by a constitutive promoter.

The five pdCpf1-07-fusion plasmids, along with pdCpf1-07, were introduced into C. glutamicum ATCC 13032::rfp::gfp containing pcrRNA-gfp (G3). The plasmid pcrRNA-gfp (G3), which originated from pcrRNA-02, was specifically engineered to facilitate the expression of crRNA that targets a region located 91 bp upstream to the +1 position of promoter F11 on the template strand of the gfp gene (Figure 1b). In conjunction with pcrRNA-gfp, the five dCpf1 fusions exhibited varying degrees of activation efficiency. The dCpf1-SigH and dCpf1-SoxS resulted in a 1.36-fold and 1.41-fold increase in activation intensity, respectively, compared to the control (Figure 1c). To ascertain the activation impact of dCpf1 fusions, the mRNA levels of the reporter gene gfp in C. glutamicum ATCC 13032::rfp::gfp were measured using RT-qPCR. The observed activation effects of various dCpf1 fusions on the expression of gfp at the transcriptional level exhibit consistency with the corresponding fluorescence intensity. However, dCpf1-Lrp exhibits a notable upregulation in transcriptional activity with a <!-- page 5 continues this paragraph | read_via: text-layer --> diminished fluorescence intensity, which suggests that the translation process may exert an influence on these outcomes.

<!-- page 5 | read_via: text-layer -->

> **Figure 2.** Development of CRISPR/dCpf1-based bifunctional regulation system in C. glutamicum. (a) Schematic diagram of gene repression and activation mediated by the fusion of dCpf1 and transcription activator SoxS. Another gene cassette encoding RFP under an individual promoter, together with GFP as indicators, was inserted into C. glutamicum ATCC 13032 genome. (b) Gene repression efficiency mediated by various dCpf1 fusions. The gene repression was achieved by the guidance of the crRNA targeting the template strand of the gene rfp. (c) Activation of GFP fluorescent protein and inhibition of RFP fluorescent protein of multiple-genes bidirectional regulation mediated by dCpf1 fusions. (d) Determination and analysis of transcription levels during GFP activation and RFP inhibition. The relative fluorescence values and the relative transcriptional levels were quantified and analyzed. The host strain that containing only pcrRNA-gfp (G3) or pcrRNA-rfp was used as control while the PC group (positive control) is an unmodified pdCpf1.07 plasmid. All data were the average of three independent studies with standard deviations. The ** indicate p < 0.01 relative to the control strain. → `figures/fig-2.md`

Due to the influence of different crRNA binding sites on the activation efficiency of CRISPRa, in order to determine the optimal binding site,34 six crRNAs were designed to target the region spanning 61−132 bp upstream the TSS of the promoter (Figure 1d). The dCpf1-SoxS was employed for the upregulation of gene expression due to its superior activation efficacy. Within the population of crRNAs, it was observed that the crRNA targeting the −91-position upstream of the TSS has a relatively favorable efficiency in terms of activation. Moreover, the intensity of GFP expression at the crRNA sites positioned at −72 relative to the TSS appeared to be comparable to that of the control group; it is plausible that the binding site efficiency of CRISPRa exhibits periodic fluctuations.

By harnessing the remarkable capabilities of Cas proteins to specifically recognize and interact with target genes, researchers have successfully devised versatile tools for diverse gene manipulation protocols.35 CRISPRa has been widely used in eukaryotes, but applications in bacterial systems have remained limited.36 In this work, five transcription activators were incorporated into the C-terminus of dCpf1 with a flexible protein linker. Among them, dCpf1-SoxS with crRNA targeting the −91-position upstream of the TSS showed the best activation effect. The CRISPRa system was constructed in C. glutamicum and the precise activation of target genes was achieved for the first time. However, due to the selection of transcriptional activators and the limited adaptability of targeted binding sites, the enhancement of transcriptional activation can be further optimized. In addition to the fusion of transcription activators with Cas, an alternative approach involves the recruitment of transcription activators in proximity to Cas through molecular linkage mechanisms, such as VPR, SunTag, and SAM.37,38 Numerous studies have documented that the fusion of multiple transcription factors exhibits enhanced activation efficiency, which is an alternative.39

Furthermore, further investigation is warranted to screen more efficient dCpf1 fusion transcription factors.

##### 3.2. Development of the CRISPR/dCpf1-Based Bifunctional Regulation System in C. glutamicum

To construct a CRISPR/dCpf1-based bifunctional regulation system that can implement the transcriptional activation and inhibition of multiple genes simultaneously with various crRNAs, the transcriptional inhibitory characteristics of these dCpf1 fusions with activators were further evaluated. A modified host strain C. glutamicum ATCC 13032::rfp::gfp with constitutive expression of RFP and GFP reporters was employed to explore the potential impact of activators on the original inhibitory function of dCpf1. To assess the effects of <!-- page 6 continues this paragraph | read_via: text-layer --> transcriptional inhibition, a recombinant plasmid, pcrRNA-rfp was generated to express crRNA specifically targeting the template strand of the rfp gene.

<!-- page 6 | read_via: text-layer -->

> **Figure 3.** Metabolic pathway modulation for SA production using bifunctional regulation system. (a) Engineering of the SA biosynthesis-related pathway mediated by the dCpf1-SoxS fusion. (b) Effect of single or combined inhibition of pathway genes through bifunctional transcriptional regulation system on SA production. (c) Effect of single or combined activation of pathway genes through bifunctional transcriptional regulation system on SA production. (d) Metabolic pathway modulation mediated by the dCpf1-SoxS fusion of several strains. (e) Time profiles of SA production of recombinant strains with multiple-genes bifunctional transcriptional regulation. Wild-type C. glutamicum 13032 was used for fermentation as control, and the strain expressing dCpf1 but without crRNA was also tested as the PC group (positive control). PTS, phosphotransferase system; PYR, pyruvate; GL, glycerol; G6P, glucose 6-phosphate; F6P, fructose 6-phosphate; R5P, ribose 5-phosphate; E4P, erythrose 4-phosphate; PEP, phosphoenolpyruvate; DAHP, 3-deoxy-D-arabinoheptulosonate 7-phosphate; DHQ, 3-dehydroquinate; DHS, 3-dehydroshikimate; S3P, shikimate 3-phosphate. “+” in the table indicates that the corresponding gene is activated, “-” indicates that the corresponding gene is inhibited. All data were the average of three independent studies with standard deviations. → `figures/fig-3.md`

When the dCpf1 was fused with transcription activators and guided by crRNA targeting rfp, all of the resulting dCpf1 fusions exhibited different degrees of effect in repressing gene expression through the CRISPRi. However, after fusing the dCpf1 protein with Sigma, Lrp, and SigH transcription activators, the resulting fusions were less effective in weakening the target gene than the unmodified dCpf1 protein (Figure 2b). It may be attributed to the influence of transcription factor recruitment on the inhibition of RNA polymerase. To investigate the potential synchronization and interference between activation and inhibition, the crRNA-rfp and crRNA-gfp arrays were engineered to incorporate dCpf1 fusions, which were designed to selectively bind to the coding region of the rfp gene and the −91-position upstream region of promoter F11, respectively (Figure 2a). Consequently, this led to the simultaneous occurrence of repression in the expression of RFP and activation in the transcription of GFP in C. glutamicum. The evident observation reveals that both the unaltered dCpf1 and the dCpf1 fused with Sigma, Omega, and SoxS exhibited a noteworthy inhibitory impact; the fusion of dCpf1 with Lrp, SigH, and SoxS exhibited a notable effect of activation. The fusion of dCpf1 with Sigma and Omega exhibited a robust inhibitory impact and a comparatively modest activation capacity. Conversely, dCpf1 fused with Lrp and SigH demonstrated a notable activation effect but a relatively weaker inhibition effect. Surprisingly, the fusion dCpf1-SoxS exhibited noteworthy activation and inhibition effects, rendering it capable of facilitating effective bifunctional regulation in C. glutamicum (Figure 2c).

Furthermore, the verification of transcriptional levels was conducted using RT-qPCR to demonstrate the disparity in fluorescence intensity between GFP and RFP facilitated by various fusions; the activation efficiency of dCpf1-Lrp, dCpf1-SigH, and dCpf1-SoxS on the gfp gene exhibited a notable enhancement, resulting in a respective increase of 1.07-, 1.46-, and 1.42-fold compared to the natural expression. On the other hand, the inhibitory effectiveness of dCpf1-Sigma, dCpf1-Omega, and dCpf1-SoxS on the rfp gene is observed to be significant, with measurements of 0.21, 0.08, and 0.24 times the level of natural expression, respectively. Therefore, we chose dCpf1-SoxS to construct a bifunctional transcriptional regulation system. These results indicate that the bifunctional transcriptional regulation system of C. glutamicum mediated by the activator SoxS and co-operated by CRISPRi and CRISPRa has been successfully established.

<!-- page 7 | read_via: text-layer -->

The preceding investigation demonstrated the utilization of CRISPRi, as a substitute for gene deletion, was employed to repress gene transcription in C. glutamicum.40 However, the transcriptional regulations were unidirectional, lacking the ability to precisely control regulation. In this study, the successful establishment of a bifunctional transcriptional regulation system was achieved through the introduction of the fusion dCpf1-SoxS. This system effectively combines the roles of dCpf1-SoxS in DNA-targeted binding and in promoting the function of RNA polymerase, resulting in the simultaneous occurrence of transcriptional repression and activation. The fusion dCpf1-SoxS binds to the target genomic DNA sequence, creating a steric hindrance that prevents other DNA-binding proteins from promoting gene expression. While it binds to the position of 61−132 bp upstream of the TSS, it will show a good activation effect on the transcriptional activation of downstream genes by recruiting RNAP. According to our experiment, −91 bp may be the best site for transcriptional activation. The system exhibits potential for universal adaptation in metabolic regulation, providing a novel strategy for the biosynthesis of high-value products by C. glutamicum.

##### 3.3. Metabolic Pathway Modulation for SA Production Using the Bifunctional Regulation System

The bifunctional regulation system was implemented to modulate the biosynthesis of SA, a crucial intermediate in the production of aromatic amino acids.41 To increase the production of SA, it becomes imperative to manipulate the glucose transport system and glycolysis process for increasing the supply of precursors.42−44 In addition, the accumulation of SA can be facilitated by preventing further downstream conversion into aromatic amino acids.43,44 The bifunctional regulation system was utilized to inhibit the expression of genes hdpA, aroK, and pyk in the wild-type C. glutamicum ATCC13032, thereby minimizing the diversion of precursor phosphoenolpyruvate (PEP) during glucose transportation and reducing SA consumption. Furthermore, this system was employed to activate the expression of genes ptsH, iolP, and tkt, leading to an improved supply of glucose and an enhanced accumulation of precursor erythrose 4-phosphate (E4P). The genes aroG, aroB, aroD, and aroE comprising the synthesis pathway of SA were concurrently activated using the same strategy. Additionally, a feedback-resistant DAHP synthase encoded by the gene *aroG*^S180^ from *E. coli* was introduced to improve the yield of SA further (Figure 3a).45

First, the genes aroK, pyk, ptsH, and hdpA were individually inhibited. Compared to the control strain, the recombinant strains SYY-01, SYY-02, SYY-03, and SYY-04 exhibited increased SA production, with enhancements of 3.33-, 4.75-, 2.28- and 2.53-fold, respectively (Figure 3b). The weakening of genes has different effects on the physiological state of cells and the ability of glucose utilization (Supporting Information Figure S1a,b). Notably, SYY-02 demonstrated a relatively robust glucose consumption capacity, resulting in a residual glucose content of merely 3.6 g/L at the end of fermentation. Meanwhile, it accumulated relatively high biomass, which may lead to its higher SA production. In general, the fact that aroK is the most critical gene affecting the efficient production of SA is illustrated. Subsequently, based on the inhibition of gene aroK, we combined the inhibition of other genes to seek the gene editing combination with the highest SA yield. The relative transcription levels of these genes showed a significant reduction, which indicated the effective inhibition (Supporting Information Figure S2d). The strain SYY-11 whose four genes were repressed simultaneously obtained the highest yield of SA with an increase of nearly 9 times compared to the control group. This increase in SA production was accompanied by a substantial decrease in the levels of three byproducts: aromatic amino acids, alanine, and pyruvate, which decreased by 64.3, 84.6, and 50.6%, respectively (Supporting Information Figure S2a,b). This proved that the inhibition of genes in the upstream bypass pathway effectively blocks the carbon flow of each branch, thus guiding more carbon to the synthesis pathway, which is of great significance for the accumulation of SA, and the inhibition of downstream catabolism is also helpful to increase SA production. The reliability of gene inhibition through the bifunctional regulatory system to promote the synthesis of SA in C. glutamicum was verified.

Subsequently, the effect of gene activation mediated by the bifunctional regulatory system on SA synthesis was evaluated. Specifically, the activation of genes iolP, tkt, aroG, aroB, and aroDE was carried out individually which was confirmed by analyzing their transcription levels (Supporting Information Figure S3c). The results of shake flask fermentation experiments revealed that there are disparities in bacterial biomass and residual sugar during the later stages of fermentation (Supporting Information Figure S3b). The SYY-14 exhibited a notable reduction of 18.3% in glucose consumption and a substantial increase of 12.33-fold in SA production compared with those of other strains. Based on this outcome, it can be inferred that gene aroG exhibits a pivotal function in the amalgamation of carbon flux from the pentose phosphate pathway and glycolysis pathway into the biosynthetic pathway of SA. The activation of synthetic pathway genes mediated by the bifunctional regulatory system plays an important role in the increase of SA production. Following that, we assessed the accumulation of SA in strains with simultaneous gene activation and inhibition. The production of SA in strain SYY-17, which involved the repression of arok, pyk, ptsH, and hdpA and the activation of iolP, tkt, aroG, aroB, aroD, and aroE, was 27-fold higher than that observed in the original strain (Figure 3d,e).

The regulation of multiple targets in metabolic engineering to balance metabolic flux has demonstrated significant efficacy in maximizing the biosynthesis of the desired products. Nevertheless, the conventional gene knockout strategy invariably results in the imbalance of intracellular metabolic flux, thereby detrimentally impacting the growth of strains and the conversion of fermentation substrates. In this study, the multiple gene bifunctional transcriptional regulation system was applied to the production of SA in C. glutamicum, resulting in the reallocation of carbon flux and the accumulation of SA at high concentrations. The strain SYY-17 exhibited a remarkable 27-fold increase in the production of SA compared to the original strain, effectively achieving a favorable balance of cell growth, substrate conversion, and product accumulation. However, due to the complex physiological mechanism in the cell, the yield of SA needs to be improved in the application of the bifunctional regulation system. First, it is necessary to search for appropriate binding sites for our system in order to better align the expression levels of key metabolic enzymes. Furthermore, the integration of this system can be synergistically employed in conjunction with the conventional approach of gene knockout. In this way, the nonessential genes involved in cellular growth are destroyed to limit carbon <!-- page 8 continues this paragraph | read_via: text-layer --> distribution, which is expected to further increase the yield of SA.42

<!-- page 8 | read_via: text-layer -->

> **Figure 4.** Metabolic pathway modulation for L-serine production using bifunctional regulation system. (a) Engineering of the L-serine biosynthesis-related pathway mediated by the dCpf1-SoxS fusion. (b) Effect of single or combined inhibition of pathway genes through bifunctional transcriptional regulation system on L-serine production. (c) Effect of single or combined activation of pathway genes through the bifunctional transcriptional regulation system on L-serine production. (d) Metabolic pathway modulation mediated by the dCpf1-SoxS fusion of several strains. (e) Time profiles of L-serine production of recombinant strains with multiple-genes bifunctional transcriptional regulation. Strain SER was used for fermentation as a control, and the strain expressing dCpf1 but without crRNA was also tested as the PC group (positive control). G6P, glucose 6-phosphate; PPP, pentose phosphate pathway; PEP, phosphoenolpyruvate; PYR, pyruvate. “+” in the table indicates that the corresponding gene is activated, “-” indicates that the corresponding gene is inhibited. All data were the average of three independent studies with standard deviations. → `figures/fig-4.md`

##### 3.4. Metabolic Pathway Modulation for L-serine Production Using the Bifunctional Regulation System

One additional application of the bifunctional regulation system pertains to the synthesis of L-serine in C. glutamicum13032. L-serine finds extensive application in the domains of medicine, cosmetics, and food.46 The primary objective for enhancing L-serine production involves blocking the degradation pathway of L-serine, with specific emphasis on the serine hydroxymethyl transferase accountable for the conversion of serine to glycine.47,48 The adoption of gene repression as opposed to gene deletion emerges as a feasible alternative approach. Furthermore, the enzyme 3-phosphoglycerate dehydrogenase (3-PGDH, encoded by serA), phosphoserine aminotransferase (PSAT, encoded by serB), and phosphoserine phosphatase (PSP, encoded by serC) play crucial roles in the biosynthesis pathway of L-serine.49,50 The augmentation of these three enzyme activities is anticipated to facilitate the accumulation of L-serine. In this context, the utilization of a CRISPR-assisted bifunctional transcriptional regulation system is proposed to decrease the carbon flux of the branch metabolic pathway and enhance the expression of pivotal metabolic enzymes, thereby improving L-serine production (Figure 4a).

The strain C. glutamicum ATCC13032 SER, in which gene sdaA was disrupted, was employed as the chassis cell to verify the proposed strategy.51 First, the genes glyA, pyk, and gnd were subjected to individual and combinatorial suppression through the utilization of the bifunctional transcriptional regulation system. The relative transcriptional levels of these genes indicated varying degrees of inhibition (Supporting Information Figure S4d). The SER-03 with the inhibition of gene gnd did not manifest any discernible impact on the increase of L-ser production, which could be attributed to the positioning of the gnd gene upstream of the precursor supply pathway, while the inhibition of the remaining genes has a positive effect (Figure 4b). Strain SER-07 with a combination of three genes inhibition demonstrated the most notable increase in L-serine production, displaying a 6.73-fold increase compared to the control strain (Figure 4b). It is noteworthy that this increase in serine output did not significantly affect the growth and glucose consumption of the strain, which further validated the advantages of gene inhibition by the bifunctional transcriptional regulation system in C. glutamicum (Supporting Information Figure S4a,b). Subsequently, the genes serA, serB, and serC were individually and collectively activated, and the effect of gene activation was assessed by examining their relative transcriptional levels (Supporting Information Figure S5d). Strain SER-11, three genes that were activated, showed a better effect on the yield of L-serine than single gene activation (Figure 4c). The L-serine production of strain SER-12 with the CRISPR-assisted bifunctional transcriptional regulation system exhibited a gradual and consistent increase throughout the fermentation process, ultimately accumulating to a level ten times higher <!-- page 9 continues this paragraph | read_via: text-layer --> than that of the control strain (Figure 4d,e). Additionally, a conspicuous decline in the levels of byproducts in SER-12 was observed, especially the main byproducts pyruvate and glycine, which decreased by 29.64 and 21.65%, respectively (Supporting Information Figure S5c). Overall, these results demonstrate the effectiveness of our bifunctional regulation system in enhancing the production of L-serine in C. glutamicum.

<!-- page 9 | read_via: text-layer -->

The bifunctional regulation system was utilized to suppress the genes associated with carbon source-consuming metabolic branching pathways while simultaneously enhancing the expression of key enzyme genes involved in L-serine synthesis. Consequently, a remarkable 10-fold enhancement in L-serine production was achieved in comparison to the initial strain. The feasibility of the system in facilitating widespread adoption within the endogenous synthesis pathway has been proven. However, it is imperative to further enhance the efficacy of gene activation mediated by the bifunctional regulatory system to bolster the level of L-serine production. The emergence of artificial intelligence technology presents a novel avenue for exploration. Through the establishment of large databases and the prediction of deep learning, it is possible to identify more efficient activators and target genes that can significantly enhance the yield of L-serine production, thereby facilitating a substantial breakthrough in metabolic engineering of C. glutamicum.52 The implementation of the CRISPR/dCpf1-based bifunctional regulation system in C. glutamicum has greatly facilitated the streamlined and efficient regulation of metabolic pathways. With the rapid development of synthetic biology and related fields, the CRISPR/dCpf1-based bifunctional regulation system has broad application prospects as an important metabolic tool. 

#### ASSOCIATED CONTENT

##### Supporting Information

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acs.jafc.3c08529.

All the primers used in this study and the growth, glucose consumption results and byproduct detection level during the fermentation process (PDF) 

#### AUTHOR INFORMATION

Corresponding Authors

Yu Fang −State Key Laboratory of Subtropical Silviculture,

Zhejiang A&F University, Hangzhou 311300, China; Email: ylh4@163.com Lianghong Yin −State Key Laboratory of Subtropical

Silviculture, Zhejiang A&F University, Hangzhou 311300, China; orcid.org/0000-0002-1703-9628; Email: 394834693@qq.com

Authors

Dandan Xi −Zhejiang Provincial Key Laboratory of Resources

Protection and Innovation of Traditional Chinese Medicine, Zhejiang A&F University, Hangzhou 311300, China Yuefeng Shen −Zhejiang Provincial Key Laboratory of

Resources Protection and Innovation of Traditional Chinese Medicine, Zhejiang A&F University, Hangzhou 311300, China Nana Ding −Zhejiang Provincial Key Laboratory of Resources

Protection and Innovation of Traditional Chinese Medicine, Zhejiang A&F University, Hangzhou 311300, China

Qingsong Shao −State Key Laboratory of Subtropical

Silviculture, Zhejiang A&F University, Hangzhou 311300, China; orcid.org/0000-0003-0171-5190 Yongchang Qian −Zhejiang Provincial Key Laboratory of

Resources Protection and Innovation of Traditional Chinese Medicine, Zhejiang A&F University, Hangzhou 311300, China

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.jafc.3c08529

Author Contributions §L.Y. and D.X. contributed equally to this work. Yu Fang and Lianghong Yin conceived the project and designed the experiments. Yuefeng Shen and Dandan Xi performed experiments. Lianghong Yin and Yu Fang assisted in statistical analyses. Dandan Xi wrote the draft and revised the paper. Nana Ding, Qingsong Shao, and Yongchan Qian participated in the article revision. The final manuscript was read and approved by all authors.

Funding This work was supported by the Zhejiang Provincial Natural Science Foundation of China (LZ22C200001), the National Natural Science Foundation of China (31600070), and the Scientific Research Development Foundation of Zhejiang A&F University (2023LFR020).

Notes The authors declare no competing financial interest. 

#### ACKNOWLEDGMENTS

The authors acknowledge Dr. Ping Zheng of the Tianjin Institute of Industrial Biotechnology, Chinese Academy of Sciences, for providing some strains and plasmids.

#### REFERENCES

(1) Yu, S.; Zheng, B.; Chen, Z.; Huo, Y. X. Metabolic engineering of Corynebacterium glutamicum for producing branched chain amino acids. Microb. Cell Fact. 2021, 20 (1), 230.

(2) Wang, Q.; Zhang, J.; Al Makishah, N. H.; Sun, X.; Wen, Z.; Jiang, Y.; Yang, S. Advances and perspectives for genome editing tools of Corynebacterium glutamicum. Front. Microbiol. 2021, 12, 654058.

(3) Kim, G. Y.; Kim, J.; Park, G.; Kim, H. J.; Yang, J.; Seo, S. W. Synthetic biology tools for engineering Corynebacterium glutamicum. Comput. Struct. Biotechnol. J. 2023, 21, 1955−1965.

(4) Zha, J.; Zhao, Z.; Xiao, Z.; Eng, T.; Mukhopadhyay, A.; Koffas, M. A.; Tang, Y. J. Biosystem design of Corynebacterium glutamicum for bioproduction. Curr. Opin. Biotechnol. 2023, 79, 102870.

(5) Shi, F.; Zhang, S.; Li, Y.; Lu, Z. Enhancement of substrate supply and ido expression to improve 4-hydroxyisoleucine production in recombinant Corynebacterium glutamicum ssp. lactofermentum. Appl. Microbiol. Biotechnol. 2019, 103 (10), 4113−4124.

(6) Hasegawa, S.; Jojima, T.; Suda, M.; Inui, M. Isobutanol production in Corynebacterium glutamicum: suppressed succinate by-production by pckA inactivation and enhanced productivity via the Entner-Doudoroff pathway. Metab. Eng. 2020, 59, 24−35.

(7) Cho, J. S.; Choi, K. R.; Prabowo, C. P. S.; Shin, J. H.; Yang, D.; Jang, J.; Lee, S. Y. CRISPR/Cas9-coupled recombineering for metabolic engineering of Corynebacterium glutamicum. Metab. Eng. 2017, 42, 157−167.

(8) Liu, W.; Tang, D.; Wang, H.; Lian, J.; Huang, L.; Xu, Z. Combined genome editing and transcriptional repression for metabolic pathway engineering in Corynebacterium glutamicum using a catalytically active Cas12a. Appl. Microbiol. Biotechnol. 2019, 103 (21−22), 8911−8922.

<!-- page 10 | read_via: text-layer -->

(9) Tan, Y.; Xu, D.; Li, Y.; Wang, X. Construction of a novel sacB-based system for marker-free gene deletion in Corynebacterium glutamicum. Plasmid 2012, 67 (1), 44−52.

(10) Xu, D.; Tan, Y.; Shi, F.; Wang, X. An improved shuttle vector constructed for metabolic engineering research in Corynebacterium glutamicum. Plasmid 2010, 64 (2), 85−91.

(11) Hu, J.; Li, Y.; Zhang, H.; Tan, Y.; Wang, X. Construction of a novel expression system for use in Corynebacterium glutamicum. Plasmid 2014, 75, 18−26.

(12) Hu, J.; Tan, Y.; Li, Y.; Hu, X.; Xu, D.; Wang, X. Construction and application of an efficient multiple-gene-deletion system in Corynebacterium glutamicum. Plasmid 2013, 70 (3), 303−313.

(13) Pyne, M. E.; Moo-Young, M.; Chung, D. A.; Chou, C. P. Coupling the CRISPR/Cas9 system with lambda red recombineering enables simplified chromosomal gene replacement in Escherichia coli. Appl. Environ. Microbiol. 2015, 81 (15), 5103−5114.

(14) Liu, J.; Wang, Y.; Lu, Y.; Zheng, P.; Sun, J.; Ma, Y. Development of a CRISPR/Cas9 genome editing toolbox for Corynebacterium glutamicum. Microb. Cell Fact. 2017, 16 (1), 205.

(15) Yao, C.; Hu, X.; Wang, X. Construction and application of a CRISPR/Cas9-assisted genomic editing system for Corynebacterium glutamicum. AMB Express 2021, 11 (1), 70.

(16) Luo, M. L.; Leenay, R. T.; Beisel, C. L. Current and future prospects for CRISPR-based tools in bacteria. Biotechnol. Bioeng. 2016, 113 (5), 930−943.

(17) Gauttam, R.; Seibold, G. M.; Mueller, P.; Weil, T.; Weiß, T.; Handrick, R.; Eikmanns, B. J. A simple dual-inducible CRISPR interference system for multiple gene targeting in Corynebacterium glutamicum. Plasmid 2019, 103, 25−35.

(18) Maximiano, M. R.; Távora, F. T. P. K.; Prado, G. S.; Dias, S. C.; Mehta, A.; Franco, O. L. CRISPR genome editing technology: a powerful tool applied to developing agribusiness. J. Agric. Food Chem. 2021, 69 (23), 6379−6395.

(19) Bannikov, A. V.; Lavrov, A. V. CRISPR/CAS9, the king of genome editing tools. Mol. Biol. 2017, 51 (4), 514−525.

(20) Zetsche, B.; Gootenberg, J. S.; Abudayyeh, O. O.; Slaymaker, I. M.; Makarova, K. S.; Essletzbichler, P.; Volz, S. E.; Joung, J.; van der Oost, J.; Regev, A.; et al. Cpf1 is a single RNA-guided endonuclease of a class 2 CRISPR-Cas system. Cell 2015, 163 (3), 759−771.

(21) Fagerlund, R. D.; Staals, R. H.; Fineran, P. C. The Cpf1 CRISPR-Cas protein expands genome-editing tools. Genome Biol. 2015, 16, 251.

(22) Fonfara, I.; Richter, H.; Bratovič, M.; Le Rhun, A.; Charpentier, E. The CRISPR-associated DNA-cleaving enzyme Cpf1 also processes precursor CRISPR RNA. Nature 2016, 532 (7600), 517−521.

(23) Yan, M. Y.; Yan, H. Q.; Ren, G. X.; Zhao, J. P.; Guo, X. P.; Sun, Y. C. CRISPR-Cas12a-assisted recombineering in bacteria. Appl. Environ. Microbiol. 2017, 83 (17), No. e00947-17.

(24) Tak, Y. E.; Kleinstiver, B. P.; Nuñez, J. K.; Hsu, J. Y.; Horng, J. E.; Gong, J.; Weissman, J. S.; Joung, J. K. Inducible and multiplex gene regulation using CRISPR-Cpf1-based transcription factors. Nat. Methods 2017, 14 (12), 1163−1166.

(25) Miao, C.; Zhao, H.; Qian, L.; Lou, C. Systematically investigating the key features of the DNase deactivated Cpf1 for tunable transcription regulation in prokaryotic cells. Synth. Syst. Biotechnol. 2019, 4 (1), 1−9.

(26) Li, M.; Chen, J.; Wang, Y.; Liu, J.; Huang, J.; Chen, N.; Zheng, P.; Sun, J. Efficient multiplex gene repression by CRISPR-dCpf1 in Corynebacterium glutamicum. Front. Bioeng. Biotechnol. 2020, 8, 357.

(27) Zhang, X.; Wang, J.; Cheng, Q.; Zheng, X.; Zhao, G.; Wang, J. Multiplex gene regulation by CRISPR-ddCpf1. Cell Discovery 2017, 3, 17018.

(28) Ramesh, A.; Ong, T.; Garcia, J. A.; Adams, J.; Wheeldon, I. Guide RNA engineering enables dual purpose CRISPR-Cpf1 for simultaneous gene editing and gene regulation in Yarrowia lipolytica. ACS Synth. Biol. 2020, 9 (4), 967−971.

(29) Dong, C.; Fontana, J.; Patel, A.; Carothers, J. M.; Zalatan, J. G. Synthetic CRISPR-Cas gene activators for transcriptional reprogramming in bacteria. Nat. Commun. 2018, 9 (1), 2489.

(30) Wu, Y.; Liu, Y.; Lv, X.; Li, J.; Du, G.; Liu, L. CAMERS-B: CRISPR/Cpf1 assisted multiple-genes editing and regulation system for Bacillus subtilis. Biotechnol. Bioeng. 2020, 117 (6), 1817−1825.

(31) Yin, L.; Hu, X.; Xu, D.; Ning, J.; Chen, J.; Wang, X. Co-expression of feedback-resistant threonine dehydratase and acetohydroxy acid synthase increase L-isoleucine production in Corynebacterium glutamicum. Metab. Eng. 2012, 14 (5), 542−550.

(32) Fang, Y.; Wang, J.; Ma, W.; Yang, J.; Zhang, H.; Zhao, L.; Chen, S.; Zhang, S.; Hu, X.; Li, Y.; et al. Rebalancing microbial carbon distribution for L-threonine maximization using a thermal switch system. Metab. Eng. 2020, 61, 33−46.

(33) Tan, S.; Shi, F.; Liu, H.; Yu, X.; Wei, S.; Fan, Z.; Li, Y. Dynamic Control of 4-hydroxyisoleucine biosynthesis by modified l-isoleucine biosensor in recombinant Corynebacterium glutamicum. ACS Synth. Biol. 2020, 9 (9), 2378−2389.

(34) Fontana, J.; Dong, C.; Kiattisewee, C.; Chavali, V. P.; Tickman, B. I.; Carothers, J. M.; Zalatan, J. G. Effective CRISPRa-mediated control of gene expression in bacteria must overcome strict target site requirements. Nat. Commun. 2020, 11 (1), 1618.

(35) Lv, X.; Li, Y.; Xiu, X.; Liao, C.; Xu, Y.; Liu, Y.; Li, J.; Du, G.; Liu, L. CRISPR genetic toolkits of classical food microorganisms: current state and future prospects. Biotechnol. Adv. 2023, 69, 108261.

(36) Fontana, J.; Sparkman-Yager, D.; Zalatan, J. G.; Carothers, J. M. Challenges and opportunities with CRISPR activation in bacteria for data-driven metabolic engineering. Curr. Opin. Biotechnol. 2020, 64, 190−198.

(37) Strezoska, Ž.; Dickerson, S. M.; Maksimova, E.; Chou, E.; Gross, M. M.; Hemphill, K.; Hardcastle, T.; Perkett, M.; Stombaugh, J.; Miller, G. W.; et al. CRISPR-mediated transcriptional activation with synthetic guide RNA. J. Biotechnol. 2020, 319, 25−35.

(38) Tanenbaum, M. E.; Gilbert, L. A.; Qi, L. S.; Weissman, J. S.; Vale, R. D. A protein-tagging system for signal amplification in gene expression and fluorescence imaging. Cell 2014, 159 (3), 635−646.

(39) Liu, Y.; Wan, X.; Wang, B. Engineered CRISPRa enables programmable eukaryote-like gene activation in bacteria. Nat. Commun. 2019, 10 (1), 3693.

(40) Cleto, S.; Jensen, J. V.; Wendisch, V. F.; Lu, T. K. Corynebacterium glutamicum metabolic engineering with CRISPR interference (CRISPRi). ACS Synth. Biol. 2016, 5 (5), 375−385.

(41) Ghosh, S.; Chisti, Y.; Banerjee, U. C. Production of shikimic acid. Biotechnol. Adv. 2012, 30 (6), 1425−1431.

(42) Komera, I.; Gao, C.; Guo, L.; Hu, G.; Chen, X.; Liu, L. Bifunctional optogenetic switch for improving shikimic acid production in E. coli. Biotechnol. Biofuels Bioprod. 2022, 15 (1), 13.

(43) Chen, K.; Dou, J.; Tang, S.; Yang, Y.; Wang, H.; Fang, H.; Zhou, C. Deletion of the aroK gene is essential for high shikimic acid accumulation through the shikimate pathway in E. coli. Bioresour. Technol. 2012, 119, 141−147.

(44) Sheng, Q.; Yi, L.; Zhong, B.; Wu, X.; Liu, L.; Zhang, B. Shikimic acid biosynthesis in microorganisms: current status and future direction. Biotechnol. Adv. 2023, 62, 108073.

(45) Ger, Y. M.; Chen, S. L.; Chiang, H. J.; Shiuan, D. A single Ser-180 mutation desensitizes feedback inhibition of the phenylalanine-sensitive 3-deoxy-D-arabino-heptulosonate 7-phosphate (DAHP) synthetase in Escherichia coli. J. Biochem. 1994, 116 (5), 986−990.

(46) Xu, G.; Zhang, X.; Xiao, W.; Shi, J.; Xu, Z. Production of L-serine and its derivative L-cysteine from renewable feedstocks using Corynebacterium glutamicum: advances and perspectives. Crit. Rev. Biotechnol. 2023, 1−14.

(47) Zhang, X.; Xu, G.; Shi, J.; Koffas, M. A. G.; Xu, Z. Microbial production of l-serine from renewable feedstocks. Trends Biotechnol. 2018, 36 (7), 700−712.

(48) Wang, C.; Wu, J.; Shi, B.; Shi, J.; Zhao, Z. Improving L-serine formation by Escherichia coli by reduced uptake of produced L-serine. Microb. Cell Fact. 2020, 19 (1), 66.

(49) Peters-Wendisch, P.; Netzer, R.; Eggeling, L.; Sahm, H. 3-Phosphoglycerate dehydrogenase from Corynebacterium glutamicum: the C-terminal domain is not essential for activity but is required for inhibition by L-serine. Appl. Microbiol. Biotechnol. 2002, 60 (4), 437− 441.

<!-- page 11 | read_via: text-layer -->

(50) Mundhada, H.; Seoane, J. M.; Schneider, K.; Koza, A.; Christensen, H. B.; Klein, T.; Phaneuf, P. V.; Herrgard, M.; Feist, A. M.; Nielsen, A. T. Increased production of L-serine in Escherichia coli through Adaptive Laboratory Evolution. Metab. Eng. 2017, 39, 141− 150.

(51) Netzer, R.; Peters-Wendisch, P.; Eggeling, L.; Sahm, H. Cometabolism of a nongrowth substrate: L-serine utilization by Corynebacterium glutamicum. Appl. Environ. Microbiol. 2004, 70 (12), 7148−7155.

(52) Cheng, Y.; Bi, X.; Xu, Y.; Liu, Y.; Li, J.; Du, G.; Lv, X.; Liu, L. Artificial intelligence technologies in bioprocess: opportunities and challenges. Bioresour. Technol. 2023, 369, 128451.
