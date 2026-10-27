# Full text — chen-2020-terpenoid-flavor

Source file: `12 terpenoid flavor and fragrance.pdf`. Page markers give the 1-based PDF page index. DRAFT built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2); reading order, headings, captions and hyphenation are mechanical and must be checked (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

**Metabolic Engineering Strategies for Sustainable Terpenoid Flavor and Fragrance Synthesis**

Xixian Chen, Congqiang Zhang, and Nicholas D. Lindley*

Cite This: J. Agric. Food Chem. 2020, 68, 10252−10264 Read Online

ACCESS Metrics & More Article Recommendations

ABSTRACT: Terpenoids derived from plant material are widely applied in the flavor and fragrance industry. Traditional extraction methods are unsustainable, but microbial synthesis offers a promising solution to attain efficient production of natural-identical terpenoids. Overproduction of terpenoids in microbes requires careful balancing of the synthesis pathway constituents within the constraints of host cell metabolism. Advances in metabolic engineering have greatly facilitated overcoming the challenges of achieving high titers, rates, and yields (TRYs). The review summarizes recent development in the molecular biology toolbox to achieve high TRYs for terpenoid biosynthesis, mainly in the two industrial platform microorganisms: Escherichia coli and Saccharomyces cerevisiae. The biosynthetic pathways, including alternative pathway designs, are briefly introduced, followed by recently developed methodologies used for pathway, genome, and strain optimization. Integrated applications of these tools are important to achieve high “TRYs” of terpenoid production and pave the way for translating laboratory research into successful commercial manufacturing. KEYWORDS: metabolic engineering, pathway balancing, terpenoids, microbial cell factories

## ■ INTRODUCTION

Terpenoids or isoprenoids are the most structurally diverse natural products found in nature. There are more than 50 000 terpenoids identified to date, including the familiar compounds such as cholesterol, vitamin A, and natural rubber.1,2 As the largest class of secondary metabolites, many isoprenoids participate in essential biological processes in their natural hosts. Carotenoids, for instance, are light-harvesting tetraterpenoids involved in the photosynthesis process while protecting hosts from harmful UV radiation.3,4 Strigolactones, a subclass of apocarotenoids, are essential plant hormones that regulate shoot branching and root architecture.5 Because of the broad spectrum of biological functions, many terpenoids are widely applied in our daily life, for example, as flavor and fragrance molecules. For instance, linalool, a monoterpene, is widely used in perfumes and toiletries. Recently heightened consumer awareness and improved lifestyle have led to an increased demand for natural flavor and fragrance compounds, which are currently furnished predominantly by chemical synthesis. Economically, the extraction from plant material is expensive due to the often very low levels of such compounds in plant material (mg/kg at best) and this would necessitate enormous land-use being dedicated to nonfood crops when the struggle to feed an increasing world population is a major issue. As an example, it would require 50−100 tons of raspberries which is equivalent to 20 ha of land to produce a single gram of natural α-ionone:6,7 raspberries contain between 9 and 18 μg/ kg of α-ionone.8 In addition, the lengthy growth period of such plants is subject to high levels of variability due to soil, climate, and geographical differences creating supply chain difficulties for companies. Alternative means of manufacturing is required;

© 2019 American Chemical Society metabolic engineering technologies offer a safer, more productive, and sustainable solution. Metabolic engineering applies genetic engineering tools to modulate existing and heterologous pathways in living cells (cell factories) to overproduce chemicals and pharmaceutical products with high titers, rates, and yields (TRYs),9,10 generating nature-identical molecules without some of the stereochemistry problems associated with chemical synthesis. Furthermore, such strategies generate specific molecules and the production process can be tuned to avoid producing some of the less desirable side products with safety issues. Over the years, metabolic engineering has come to understand that achieving high TRYs for commercial production is more than simply overexpressing the pathway enzymes. The desirable metabolic flux needs to be harmonized with cell growth in order to maximize the overall productivity. To achieve that, the intellectual foundation of metabolic engineering encompasses a number of mathematical tools to elucidate pathway fluxes and thermodynamics, and genetic tools to rationally or combinatorically optimize the pathway.10 In recent years, rapid progress has been made to engineer cell factories to achieve unprecedented TRYs. In this review, we will focus on the recent advances in the molecular biology toolbox and creative pathway designs in model microorganisms (E. coli and <!-- page 2 continues this paragraph | read_via: text-layer --> S. cerevisiae) to produce high TRYs of flavor and fragrance terpenoids, particularly, C10−C15 volatile terpenoids in a nonexhaustive overview. C40 carotenoids are also included, as they are important precursors to flavor and fragrance molecules.11 Specifically, pathway design (both natural and artificial pathways), optimization (transcriptional control, translational and post-translational control), and genomic modifications to improve the cell factory performance will be discussed. Media optimization12 and bioprocess optimization, which are complementary to the genetic engineering effort,13 are not the focus of this review and are detailed elsewhere.14

Special Issue: 12th Wartburg Symposium on Flavor Chemistry and Biology

Received: October 3, 2019 Revised: December 20, 2019 Accepted: December 23, 2019 Published: December 23, 2019

<!-- page 2 | read_via: text-layer -->

### Pathway Design.

#### Biosynthesis of the Building Blocks: IPP and DMAPP.

Despite the rich structural diversity found within the terpenoid family, these molecules are all polymerized from two five-carbon molecules, namely, isopentenyl pyrophosphate (IPP) and dimethylallyl pyrophosphate (DMAPP). In nature, IPP and DMAPP are mainly produced through mevalonate and nonmevalonate pathways (Figure 1). The nonmevalonate pathway is unique to eubacteria and plant plastids: it converts glyceraldehype-3-phosphate (G3P) and pyruvate to IPP and DMAPP through seven enzymatic steps (Table 1), four of which (Dxs, IspD, IspF, and Idi (SIDF)) were initially identified as the rate-limiting enzymes in E. coli.15 Metabolite profiling of a SIDF-overexpressing E. coli strain discovered that 2-C-Methyl-d-erythritol-2,4-cyclopyrophosphate (MEC), the precursor to IspG, was actively exported to the media, suggesting that the [4Fe-4S] cluster-containing IspG enzyme is a major bottleneck enzyme.16,17 However, overexpressing IspG in E. coli resulted in limited improvement in cellular productivity,18,19 partly because of the cytotoxicity of 1-hydroxy-2-methyl-2-(E)-butenyl-4-diphosphate (HMBPP), the product of IspG, but also due to the poor cellular solubility of IspG.20,21 Furthermore, because of the absence of an efficient [4Fe-4S] cluster system in S. cerevisiae, heterologous overexpression of the nonmevalonate pathway in S. cerevisiae has not been commercially successful despite significant engineering efforts to marginally functionalize IspG and IspH in the eukaryotic cell.21,22 Improvement of IspG and IspH activities remains a significant bottleneck to generate high pathway flux in this essential part of the nonmevalonate pathway.

> **Figure 1.** Schematic representation of the upstream biosynthetic pathways to produce the terpenoid building blocks: IPP and DMAPP. Many researchers have been focused on optimizing the two natural pathways: the mevalonate and nonmevalonate pathways. The red enzymes are the rate-limiting enzymes that have been reported in the literature so far. Recently, there are reports showing the alternative, artificial pathways to produce IPP and DMAPP from isopentenol (alternative pathway 2) and dimethylallylpentenol (alternative pathway 1), respectively. Please refer to abbreviations for the full name of metabolites and enzymes. → `figures/fig-1.md`

In contrast, the mevalonate pathway, which is mainly found in eukaryotes and plant cytosol, has been more successfully overexpressed in bacteria23 and yeast.24 It diverts carbon flux from acetyl-coA to IPP via six enzymatic steps (Table 1). Single-gene titration results showed that HMGR, MK, PMK, and Idi are rate-limiting steps.23,25−27 Moreover, MK from S. cerevisiae is subjected to feedback inhibition by DAMPP, GPP and FPP,28,29 and intracellular PMK concentration is decreased significantly when E. coli responds to toxicity of IPP-accumulation.30 These post translational regulations reiterate the importance of balancing the pathway flux. Recently, alternative mevalonate pathways, bifurcation from either MVA or MVAP, have been identified in Archaea and Chloroflexi bacteria,31−33 highlighting the interesting evolutionary malleability of the lower mevalonate pathways (Figure 1). These pathway diversifications have inspired researchers to design and validate artificial biosynthetic pathways from isoprenoid alcohol to produce IPP and DMAPP.17,34−36 Lund et al. supplemented dimethylallyl alcohol (DMAA) or isopentenol (ISO) directly into E. coli media, which were further phosphorylated to DMAPP or IPP by two kinases, PhoN and IPK, respectively (Figure 1).35 The 5 mM alcohol precursor has been converted to ∼200 mg/L lycopene (Table 2), which is approximately 60% conversion rate. Clomburg et al. further designed pathways to produce the isoprenoid alcohols from central carbon metabolites and delineated three possible routes from acetyl-coA, ketones, aldehydes, carboxylic acids, or α-keto acid. In their study, the alternative pathway from acetyl-coA to DMAA was demonstrated, and 0.6 g/L geraniol was produced from 40 g/L glycerol through this artificial pathway.34 It is noted that <!-- page 3 continues this paragraph | read_via: text-layer --> DMAA was also accumulated, suggesting the kinases that phosphorylate DMAA could be rate-limiting. The artificial pathway has reduced energetic and redox requirements, potentially leading to higher theoretical yield (Table 1) but the pathway uses isopentenol as a pathway substrate and is therefore dependent on a petrochemical feedstock. While the specific energy requirements of the synthesis pathway appear favorable, the use of a petrochemical substrate is not really a sustainable situation.

> **Table 1.** Comparison of Native and Artificial Pathways to Generate Isoprenoids Precursorsa → `tables/table-1.md`

<!-- page 3 | read_via: text-layer -->

> **Table 2.** Summary of Recently Achieved High TRYs of Flavor and Fragrance Terpenoids Production in Engineered E. coli or S. cerevisiaea → `tables/table-2.md`


#### Diversification of Terpenoid Structures.

After synthesizing the building blocks, IPP and DMAPP are further condensed to form larger isoprenoid precursors, such as GPP (C10), FPP (C15), and GGPP (C20) (Figure 2). The majority of terpenoid precursors are synthesized by trans-prenyltransferases. Interestingly, cis-prenyltransferases that synthesize NPP, Z,E-FPP, or Z,Z-FPP were discovered in the trichrome of tomatoes (Figure 2),37−39 providing additional sources to diversify the terpenoid backbones.40 One interesting application of cis-isoprenoid precursor is to engineer an orthogonal biosynthetic pathway to bypass the host’s regulatory network. The strategy was used to produce limonene from NPP in S. cerevisiae. Since the endogenous yeast FPP synthase cannot metabolize NPP, incorporating the orthogonal pathway reduced carbon loss by avoiding the competition from FPP synthase and effectively improved the titer of limonene by 6-fold to nearly 1 g/L (Table 2).41 Similarly, Ignea et al. observed that when both NPP and GPP were available, monoterpenoids titers were markedly increased by 2 to 3-fold as compared to when only GPP was available in S. cerevisiae.42

Their results suggested that the low monoterpenoid production is mainly because of the low availability of its diphosphate precursors.

These prenyl diphosphate backbones undergo dephosphorylation to form terpenes, which are catalyzed by terpene synthases or cyclases. Depending on the products formed, terpene synthases are classified into monoterpene synthases to produce monoterpenoids (C10), sesquiterpene synthase to produce sesquiterpenoids (C15), or diterpene synthase to <!-- page 4 continues this paragraph | read_via: text-layer --> produce diterpenoids (C20), etc. These are amazingly polyvalent enzymes which transform the same substrate to largely different products.43 Certain similarity of the binding pocket is expected such as the aspartate rich (DDxxD) region,44 and yet a minor mutation near the active site can result in a totally different product being formed.45 This renders functional assignment of terpene synthases, a daunting task and limiting the possibility of in silico screening to find the best enzymes until such time as the fine details of structure−function relationships have been clearly established. A computer-aided predictive framework has been established to predict the activity of terpene synthases, although the scope is limited to several successful cases.46,47 More importantly, platform organisms with elevated isoprenoid precursor supply have been engineered to facilitate the discovery of terpene synthases, expanding the repository of terpenes and terpene synthases.48,49 For example, Mischko and coauthors used an E. coli strain with overexpressed nonmevalonate pathway enzymes as a screening platform and identified two novel sesquiterpene synthases, β-copaene and cubebol synthases, from the <!-- page 4 continues this paragraph (after the Figure 2 and Figure 3 blocks) | read_via: text-layer --> Basidomycota Coniophora puteana, enabling the successful production of 215 mg/L β-copaene and 497 mg/L cubebol in microbial cells (Table 2).49 Similarly, viridiflorol synthase from Agrocybe aegerita was isolated and engineered to produce 25.7 g/L viridiflorol in metabolically engineered E. coli.50 Generally, terpene synthases have low catalytic efficiency,50,51 and hence, they are often the bottleneck enzyme along the biosynthetic pathway. A principle component analysis of targeted proteomics data suggested that elevating monoterpene synthases concentration would increase pathway productivity. Indeed, by introducing an additional limonene synthase gene, limonene production increased by ∼40%.52 Moreover, an in vitro study has suggested sesquiterpene synthase is subjected to product inhibition, further exacerbating its poor kinetics.53 Therefore, engineering terpene synthases is indispensable to boost up the pathway productivity.

<!-- page 4 | read_via: text-layer -->

> **Figure 2.** Schematic representation of the downstream biosynthetic pathways from IPP and DMAPP. IPP and DMAPP are first condensed by prenyltransferases to form larger isoprenoid precursors, such as GPP, FPP, and GGPP. These larger precursors are transformed to terpenoids by terpene synthases or cyclases. In this review, we are mainly focused on monoterpenoids from GPP, sesquiterpenoids from FPP, and carotenoids from GGPP. Carotenoids can be further oxidized to form the apocarotenoids by CCD enzymes. Some examples of monoterpenoids, sesquiterpenoids, carotenoids, and apocarotenoids are shown. Please refer to Abbreviations Used for the full name of metabolites and enzymes. → `figures/fig-2.md`

> **Figure 3.** Illustrations of molecular biology tools used in metabolic engineering. The transcriptional, translation, and post-translational controls are mainly applied to balance and optimize biosynthetic pathways. Genomic engineering is mainly focused on improving the chassis organisms. → `figures/fig-3.md`

The terpene hydrocarbon backbone can be functionalized with oxidative enzymes such as cytochrome P450 (CYPs). CYPs activate the inert structure and provide a handle for further structural diversification.54 CYPs are versatile enzymes <!-- page 5 continues this paragraph | read_via: text-layer --> that can be tailored to oxidize a variety of non-natural substrates.55 For example, the bacillus CYP450 BM3 has been modified to hydroxylate α- and β-ionone,56,57 providing an alternative synthetic route to produce hydroxy-ionones. Functional expression of CYPs in E. coli is difficult, because these enzymes are membrane-bound; significant engineering has been put forth to overcome the short-comings.58 Instead of E. coli, S. cerevisiae would be a preferred host to overexpress CYPs, although a great deal of optimization of the redox partners is still required.59 An interesting approach is to coculture E. coli and S. cerevisiae and to take advantage of unique properties and functions of both microorganisms. The division-of-labor method has led to successful production of dioxygenated taxol precursor and nootkatone.60

<!-- page 5 | read_via: text-layer -->

#### Balance the Biosynthetic Pathway.

While making the right selection of the pathway genes is a critical step involving enzyme screening from various hosts and engineering of the protein (truncations and fusions often improving enzyme solubility and overall expression as well as more specific directed evolution strategies to improve specificity or intrinsic catabolic efficiency), numerous examples have proved that fine-tuning of pathway gene expression is critical to maximize the metabolite production in a cell factory. The balancing of pathway lies in three main dimensions, transcription, translation, and post-translational modifications (Figure 3).61 At the transcriptional level, promoters of different transcriptional efficiencies can be used to balance the mRNA of multiple genes. This is the most commonly employed approach but does not always lead to a corresponding increase in active protein. At the translational level, RBSs or 5′UTRs of different strengths are used for accommodating some inefficient enzymes, effectively improving translational efficiency. Lastly at post-translational levels, colocalization of enzymes and enzyme fusions could increase local substrate concentration and facilitate substrate-channelling. To obtain the high TRYs, combinations of these control strategies have often to be applied. One recent methodology, multidimensional heuristic process (MHP), has been developed to integrate transcriptional and translational controls into global and local optimization, respectively.61 The strategy is very effective and efficient in optimizing biochemical productions with reduced combinations but sufficient resolution and offers an alternative to the exhaustive combinatory technologies requiring extensive automation.

#### Transcriptional Control.

The finely tuned gene expression of pathway enzymes is critical to maximize the metabolite production in a cell factory. Promoters substantially influence gene expression and have been extensively studied in metabolic engineering. In a very broad sense, there are three main elements that have been explored for promoter engineering: the DNA sequences of promoters, the transcription factors (TFs), and the metabolite or environmental cues that interact with the TFs. The genetic architecture of promoters is well-understood, and key regions that determine promoter strengths have been identified through saturation mutagenesis.62 Promoter libraries covering over 100-fold variations in strengths have been developed and characterized in model organisms.63−67 In E. coli, the bacteriophage promoter system (i.e., T7 polymerase and T7 promoter) is often utilized, as it is orthogonal to bacterial native transcription system.68,69

Mutating the transcription start site (TSS) of T7 promoter results in different rate of transcription initiation and alters mRNA concentrations. Using the T7 promoter and three variants with predetermined strengths, Zhang and co-workers were able to evaluate and model the transcriptional landscape of the glucose uptake and nonmevalonate pathway enzymes.63

Eukaryotic promoters are more complex than those of prokaryotes. In S. cerevisiae, the strong GAL1 and TDH3 promoters are often used. A recent study demonstrated that the GAL promoters induced higher protein expression in the stationary phase in S. cerevisiae.70 The delayed expression is favorable to decouple biomass accumulation from metabolite production, especially when the gene products inhibit microbial growth. One shortcoming is that these native promoters are very long, making them cumbersome to be applied in multigene expression control. To address the challenge, a set of minimal promoters that have been trimmed from GAL1 and TDH3 promoters without loss of promoter strengths have been engineered, widening the promoter engineering application in S. cerevisiae.67 It is worth noting that weak promoters could be applied to down-regulate undesirable gene expressions that divert pathway flux. For example, the ergosterol pathway in S. cerevisea will deplete intracellular FPP pool. To reduce the carbon loss, Xie et al. identified a HXT1 promoter which was weaker than the native promoter of ergosterol pathway genes (pERG9) at low-glucose conditions.71 When pERG9 was replaced with pHXT1, the downstream gene expression was reduced by 10-fold71 and redirected the flux toward β-carotene synthesis.

Above examples used inducible promoters. They are advantageous, as compared to autoinducible promoters, to control the initiation time of gene expression, especially when the products formed are toxic to the host cells. However, chemical inducers like IPTG inevitably add on cost to industrial fermentation. Promoters that are regulated by abiotic conditions such as oxygen concentrations,72 temperature,73 or pH74 are alternatives that have been explored. Essentially, the transcription factors, which respond to an environmental cue or a metabolic state to switch on or silence a gene, need to be identified and developed. Engineering these transcription factors enables metabolic engineers to control the initiation of pathway genes by simply changing the environmental conditions. In a recent study to produce astaxanthin in S. cerevisiae, a potent antioxidant compound, the biosynthetic genes were controlled by a temperature-sensitive transcription activator, Gal4M9.73 As a result, astaxanthin biosynthesis was only initiated when the fermentation temperature was shifted to a lower temperature. Decoupling production from the biomass accumulation significantly improved astaxanthin production to 235 mg/L in S. cerevisiae (Table 2).73 Another interesting idea is to use light-sensing transcription factors (Figure 3).75 For example, the marine bacterial transcription factor, EL222, is engineered to bind DNA in the presence of blue light and activate the downstream transcription.76,77 The light can be programmed to pulse at different intervals and durations, which could provide a versatile tool to control transcription though it remains to be seen whether this system can function at high cell densities in large scale fermenters with the well-documented heterogeneity and mixing constraints.

These static promoters often require constructing many combinations of gene constructs to identify the optimal transcription levels. An intelligent way is to design dynamic promoters that respond to an intracellular metabolic state.78 By using whole-genome transcript assay, Dahl and co-workers identified FPP-responsive promoters, PrstA and PgadE, that would enhance or suppress gene expressions with FPP <!-- page 6 continues this paragraph | read_via: text-layer --> accumulation, respectively. When the upstream mevalonate pathway enzymes are controlled by PgadE and the downstream sesquiterpene synthase is controlled by PrstA, the biosynthetic pathway was seen to be well balanced with no FPP detected (Figure 3).79 By using a similar strategy, zeaxanthin concentration produced by E. coli was increased 2-fold.80

<!-- page 6 | read_via: text-layer -->

The optimized strain produced 722 mg/L zeaxanthin in a fed-batch process (Table 2). Similarly, promoters that respond to ergosterol accumulation have been identified in S. cerevisiae, which repress gene expression when ergosterol accumulates.42,81 It creates a feed-back control loop at transcriptional level, reducing the isoprenoid precursors flux to form ergosterol in S. cerevisiae.

Taken together, creative designs and innovations have been carried out to engineer the promoters and control transcription. Ideally, to identify the optimal expression levels and balance the lengthy biosynthetic pathway requires simultaneous probing of all the synthetic genes at various continuous levels of genetic expressions. This thorough approach is only pragmatic when the genetic makeup of the pathway is limited to less than three enzymes.66 The biosynthetic pathway to produce terpenoids from renewable carbon sources usually comprises more than 10 enzymatic steps. It is nearly impossible to fine-tune all the genes simultaneously with high resolution. The multidimensional heuristic process (MHP) approach that groups the biosynthetic pathway enzymes into modules (synthetic operons) and controls each genetic module with well-characterized promoters will reduce the search space and allows rapid identification of the optimal gene expression.6,15,82 It also allows engineering efforts to be focused onto specific modules and fine-tune the intramodule imbalances with translational control and enzyme engineering.6

#### Translational and Post-Translational Control and Enzyme Engineering.

To control the translation, the ribosome binding sites (RBS) can be optimized with the guide of in silico design.83−86 The mutation of two or more nucleotides in the RBS region can alter the translation initiation rate by more than 50-fold in E. coli.7,50,61 The production of monoterpenes in E. coli is limited by the low availability of GPP.87 To pull pathway flux toward GPP, the expression of GPPS was engineered with a stronger RBS sequence. This increased geraniol, a rose-aroma molecule, production by 6-fold to 1119 mg/L (Table 2).88 Similarly, the production of linalool and nerolidol were increased over 10- and 28-fold to 324 and 65 mg/L, respectively, in shake flasks via a combination of promoter and RBS engineering.61 RBS tuning is effective to balance nonlinear, complex enzymatic pathways. It was efficiently applied to improve astaxanthin production which requiresa fine balance of β-carotene ketolase (CrtW) and β-carotene hydroxylase (CrtZ) to optimize the transformation steps from β-carotene. RBSs of both CrtZ and CrtW were combinatorically tuned and screened using a high-throughput assay, and astaxanthin production was effectively improved 5-fold, while astaxanthin content exceeded 80% of the total cellular carotenoid content.61 However, the mechanistic details of this type of modification appear to be incomplete as recent titration studies fail to detect a clear linear response between RBS strength and pathway flux.47 The 5′ untranslated region (UTR) between promoter and RBS seems to have other influences on translational efficiency, requiring additional elucidation before this can be rationally applied with a predictable logic. The 5′ UTR regions of Dxs, Idi, and β-carotene biosynthetic enzymes were systematically optimized, resulting in 13-fold increase in β-carotene yield.89 Despite the many successful cases of translational control by RBS or 5′ UTR modulation in E. coli, such strategies are less frequently used in S. cerevisiae, probably because the translation-initiation mechanism involved in eukaryotes is more complex. Some studies have demonstrated that engineering the mRNA secondary structure around the 5′ UTR regions in S. cerevisiae is effective to reduce protein translation.90,91 Its applications in metabolic engineering remain to be tested.

In addition to the modifications to the regulatory parts, the protein sequences can be modified to control expression. A common method is to modify the N-terminal sequences of the proteins by truncation or fusion with fusion-partners.6,50,92−94

For example, truncating the first 50 amino acids from epsilon lycopene cyclase (LcyE) enhanced its expression and correspondingly increased the ε-carotene production in E. coli.6 N-terminal or C-terminal fusion proteins, such as thioredoxin (trxA), can assist in solubilizing recombinant proteins. These methods are effective to improve recombinant protein expression in a heterologous host. However, the choice and construction of fusion-partners remain unpredictable, as shown by Park et al. when fusing trxA at the N-terminal or C-terminal of β-carotene ketolase resulting in a decrease or increase in astaxanthin production, respectively. Another interesting idea is to fuse a degradation tag to the 5′ of a competing essential gene to reduce its intracellular concentration and carbon loss to this undesired pathway. This strategy was used to produce monoterpenes in S. cerevisiae.96

The endogenous, essential farnesyl pyrophosphate synthase (Erg20) is competing for GPP, the substrate to monoterpene synthase. By destabilizing Erg20 with the degradation tag, GPP availability increased and was channelled toward linalool production without affecting the growth of S. cerevisiae. Combined with overexpressed mevalonate pathway enzymes, the protein degradation engineering method allowed 27-fold improvement in linalool production.

Besides tuning the intracellular enzyme concentration, the enzyme activity can be enhanced by enzyme engineering and screening approach. To increase the intracellular GPP concentration in E. coli, Ser81 to Phe (S81F) mutation was introduced to ispA, enabling the enzyme to accumulate more GPP instead of FPP.87 When both cineole synthase and linalool synthase expression were optimized, a total of 635 mg/L 1,8-cineole and 505 mg/L linalool were produced in a batch process, respectively (Table 2).87 Terpenoids are secondary metabolites that are usually present in low concentrations in their hosts. Therefore, it is reasonable to assume that the pathway enzymes are probably not very efficient to direct the central metabolism to terpenoid production.7 The carotenoid cleavage dioxygenase (CCD) enzymes are found to be limiting in both recombinant E. coli and S. cerevisiae to produce the apocarotenoids.7,97 By mutating a membrane-interacting α-helical sequence of CCD, the production of α-ionone7 and β-ionone97 were increased by 2- and 4- fold, respectively. Furthermore, in an attempt to create orthogonal pathways, mutagenesis of 1,8-cineole synthase from Salvia fruticosa (SfCinS1) showed that substrate selectivity between NPP and GPP was attributed to the residue Phe571. By sequence alignment, the analogous residue to F571 in Citrus limon limonene synthase (ClLimS) and S. pomifera sabinene synthase (SpSabS) were mutated. ClLimS (H570Y) and SpSabS (H561F) are 2- and 2.5-fold more active with NPP, respectively.42 In addition, probing the natural diversity is <!-- page 7 continues this paragraph | read_via: text-layer --> another effective way to find a good starting sequence template. More active geraniol synthase (GES) from Catharanthus roseus was identified from 9 GESs from various hosts, among which the geraniol titers differ by more than 10-fold.94 By screening the GGPP synthase (CrtE), phytoene synthase (CrtB), and phytoene desaturases (CrtI) from three hosts, Chen et al. identified more active enzyme variants and improved lycopene production by 22-fold in S. cerevisiae.98 Recently, Shi et al. further expanded the sequence search space to include CrtEs from 9 hosts, CrtBs from 5 hosts, and CrtIs from 7 hosts and demonstrated a new combination of CrtE from Pantoea ananatis, CrtB from P. agglomerans, and CrtI from B. trispora gave rise to 118 mg/L lycopene in the batch process.70 Another similar example in E. coli was to screen for a more active CCD enzyme, which led to an improved production of β-ionone by significantly diminishing carbon loss into secondary reactions.6

<!-- page 7 | read_via: text-layer -->

Lastly, the spatial distribution of the biosynthetic pathway enzymes can be post-translationally controlled to increase pathway flux and minimize cross-talk. This strategy is particularly important when the pathway intermediates are toxic or less stable in the cellular environment or the substrates are localized in specialized compartments in the cell.99,100 Carotenoids are hydrophobic molecules that are localized in cellular membranes. Targeting the carotenoid modifying enzymes, such as CrtZ and CrtW, to the cellular membrane is an interesting idea to increase the substrate availability. Ye and co-workers fused the membrane-bound glycerol transporter (GlpF) to the N-terminus of the fusion-protein CrtW and CrtZ (GlpF-CrtW-CrtZ): the complex improved the yield of astaxanthin by more than 2-fold.101 Fusion of enzymes is often used to bring two pathway enzymes into close proximity, thereby reducing diffusional limitations and overcoming intermediate toxicity effects by substrate channelling (Figure 3). One example concerns the fusion of CCD enzyme with LcyE. Since LcyE is a membrane protein and produces ε-carotene, the substrate of CCD, the fusion protein would localize the CCD enzyme to the membrane and bring the enzyme closer to its substrate.7 Consistent with the hypothesis, Chen and co-workers observed the importance of linker lengths in regulating the fusion protein activity; longer linker length were preferred and resulted in a 2.5-fold improvement in the overall productivity.7 Another recent example was to facilitate the transfer of cytosolic isoprenoids precursors, IPP and DMAPP to membrane-bound CrtE for GGPP synthesis. Kang and coauthors developed novel peptide tags to fuse Idi and CrtE enzymes in a 1:2 stoichiometry, allowing efficient substrate transfer to CrtE and effectively improved lycopene titer by 58% in S. cerevisiae.102

#### Genomic and Strain Optimization.

Pathway balancing is often confounded by the biological activities of host cells. Designing and building a robust chassis organism that reduces competing carbon sinks, minimizes regulatory inhibition, and tolerates compound toxicity, is highly desirable (Figure 3). “Push-and-pull” is commonly used in metabolic engineering to modify host cell metabolism and to increase precursor and cofactor availability: an essential upstream target to improve pathway flux once the pathway is functioning correctly. This has been remarkably demonstrated by Meadows and co-workers who reprogrammed central catabolism of S. cerevisiae to reduce ATP consumption and increase NADH availability. After going through >30 strain improvement steps, the group managed to achieve >130 g/L β-farnesene production in 200 000 L industrial bioreactors (Table 2).103 Traditionally, modifying a host’s genome involved the use of selection markers, which has limited multiplex efficiency and the ability to integrate long sequences into the genome. With the development of clustered regularly interspaced short palindromic repeats (CRISPR)-Cas system, researchers can carry out scar-free, multiplexed genomic modifications and examine their combinatorial effects. Li et al. have optimized the CRISPR-Cas9 system to efficiently knock out 12 kb gene, integrate 8 kb gene into the genome, and introduce mutations in up to three genes simultaneously.104 The molecular tool enabled the authors to systematically test 33 genomic targets and >100 combinations of genome modifications. The iterative strain engineering improved β-carotene production in E. coli from 7.5 mg/L to 212 mg/L in batch processes, and the optimized strain produced 2.0 g/L β-carotene in a fed-batch process (Table 2).104 The flexibility of CRISPR-Cas system was further expanded by Lian and co-workers who developed the trifunctional CRISPR system in S. cerevisiae by using three orthogonal CRISPR proteins to control transcriptional activation, transcriptional interference, and gene deletion (CRISPR-AID), respectively.105 The study showed that overexpressing a rate-limiting enzyme, down-regulating the competing essential gene, and deleting a stress-responsive transcriptional regulator in the genome simultaneously led to higher improvement in the β-carotene production than modulating one gene at a time.105

All the above-mentioned studies rationally chose the gene targets. To “push-and-pull” the flux, identifying the gene targets is paramount. In silico genome-scale modeling has been deployed to identify the gene targets103,106,107 and is detailed in a recent review.108 Despite the genome-scale model being a good approximate to the metabolic network in E. coli and S. cerevisiae, often the complex molecular network is not fully considered, phenomena such as protein expression109 or unexpected metabolite efflux16 are often overlooked. Random mutagenesis and adaptive laboratory evolution (ALE) are complementary means to quickly identify the desirable genotype modifications. Several high-throughput molecular biological tools have been developed, such as MAGE and CRMAGE, to accelerate the genomic evolution process in E. coli and S. cerevisiae.110−112 One great application of ALE is to improve strain tolerance toward compound toxicity. Many flavor and fragrance terpenoids, especially monoterpenoids, have antibacterial and antifungal properties, and hence can severely impact cell viability and limit the productivity potential achievable by industrial organisms. For example, limonene, a citrus-flavored monoterpene, inhibits S. cerevisiae growth at 60 mg/L. After adapting S. cerevisiae to limonene through 200-generations of evolution, fitness of S. cerevisiae improved by 9-fold. Reverse engineering through sequencing and gain or loss-of-function testing showed that truncating Tcb3p protein, involving lipid transport, was attributed to the improvement in fitness.113 Similarly, a mutation in ahpC, coding alkyl hydroperoxidase, alleviated limonene toxicity in E. coli.114 Another potentially interesting idea is to use cell-free biosynthesis and completely decouple cell growth from production. Purified multienzymes,51,53,115,116 cell extracts,117 or whole-cell biocatalysts54,118 can be explored. Korman and co-workers assembled 27 purified enzymes to produce monoterpenes from glucose. By carefully balancing NAD(P) H and ATP regeneration, the in vitro system is self-sustainable <!-- page 8 continues this paragraph | read_via: text-layer --> and produced >15 g/L monoterpenes, limonene, pinene, and sabinene, in 5 days (Table 2).115

<!-- page 8 | read_via: text-layer -->

Most monoterpenes and sesquiterpenes are volatile and can be secreted outside the cells. By introducing an organic layer to in situ capture the secreted terpenoids, the toxic effect on the host cells can be reduced. Han et al. demonstrated the use of green and cheap vegetable oils to extract >98% (−)-α-bisabolol from fermentation broth.119 In addition, incorporation of efflux transporters into terpenoid producing strains proved to be an effective strategy to further “push” the end products outside the cells. The use of tolC together with ABC family transporters (macAB) or MFS family transporters (emrAB or emrKY) increased the titer of amorphadiene, a sesquiterpene, by more than 3-fold.120 In contrast to monoterpenes and sesquiterpenes, carotenoids are hydrophobic tetraterpenoids that are usually sequestered in the cell membrane. Attempts to identify and engineer carotenoids-specific transporters have met with limited success.120,121 Transmission electron microscopy (TEM) images of carotene-overproducing E. coli showed irregular cell shape and ruptured cell membranes,122,123 indicating a toxic effect of carotenoids in E. coli membranes. Evidently, the main challenge to achieving high production for carotenes, such as lycopene and β-carotene, is to increase cellular storage capacity to capture carotenoids. Two interesting strategies have emerged: one is membrane engineering123,124 and the other is lipid engineering.125 Both strategies involve manipulating the phospholipid pathways. Wu and co-workers have demonstrated the membrane engineering strategy by overexpressing membrane binding proteins in E. coli to induce morphological changes to the membrane.123 The glycosyltransferase enzyme, Almgs, when overexpressed in E. coli, introduced widespread formation of intracellular membrane vesicles. When the membrane lipid pathways were overexpressed together with Almgs, the cellular β-carotene content increased by 2.7-fold, which was attributed to the increase in the cellular membrane content. The group further created artificial membrane vesicles that assisted secretion of β-carotene. They knocked out tolR and nlpI, which destabilized outer membrane integrity in E. coli and facilitated the formation of outer membrane vesicles. β-Carotene secretion was detected in the culture media and further improved through membrane lipids synthesis.124 Inspired by nature’s way to combat lipophilic products, Ma and co-workers created lipid droplets in S. cerevisiae and improved its storage capacity for lycopene. The specific yield of lycopene was further improved from 56.2 mg/g dcw to 73.5 mg/g dcw in S. cerevisiae. The optimized strain produced ∼2.4 g/L lycopene in a 5-day fed-batch process (Table 2).125 Both strategies hold the promise to increase the storage capacity of host organisms. One caveat is that the lipid pathway is also using acetyl-coA, which may be creating competition for the central carbon metabolite that is also the source precursor for terpenoid synthesis. Therefore, pulling more flux to acetyl-coA and balancing the carbon distribution between terpenoid and lipid biosynthesis are important to synergistically improve carotenoid production. One might therefore expect to see positive results by attenuating the natural ethanol pathway induced in S. cerevisiae under anoxia or high glucose flux and using the downstream acetyl-CoA as an alternative electron sink.

## ■ OUTLOOK

Today is an exciting period for metabolic engineers with many advanced molecular biology tools at our disposal. In addition, many laboratories are venturing into automated biofounderies to assist strain constructions and screening. High-throughput (HT) assays are very important to speed-up the design-build-test-learn cycle. Currently, very few flavor and fragrance terpenoids can be detected in a high-throughput manner. As a result, most proof-of-concept HT strategies are limited to products such as colored carotenoids that can be easily screened.126 Innovations such as compound-specific biosensors can address the challenge and enable metabolic engineers to embrace the full potential of HT strain engineering.127

In addition, only a handful of reports demonstrated production yields anywhere near the theoretical yields of terpenoid compounds.50,128 A recent study combined both transcription and translation controls, and enzyme engineering to improve the production of two sesquiterpene (viridiflorol and amorphadiene) to near theoretical carbon yields (0.22 g-viridiflorol/g-glucose) and high titers (25.7−30 g/L) (Table 2).50 This unfortunately remains relatively rare for such molecules, and to our knowledge, there are no such high-yield production of either monoterpenoids or carotenoids. This is can probably be related to the fact that the isoprenoid precursors, GPP (C10) and GGPP (C20), are not as readily available as FPP (C15), imposing a major constraint on pathway flux. Enzyme screening and optimization of GPP and GGPP synthases may help to unblock the situation and lead to higher carbon flux toward monoterpenoids and carotenoids, though storage limitation of the host cells is another critical reason for the lower titer achieved for carotenoids. As seen above, this reservoir effect could be overcome by increasing lipidic structures and switching from the classical model yeast to alternative production hosts, such as oleaginous yeast, should be further explored as initial results are promising.2,129

Looking forward, we anticipate a growing number of metabolically engineered strains in laboratories being translated into commercial applications. Currently many of the strain improvement programs are getting close to production values which envisage commercial production, and the sustainability issue is likely to promote this shift toward a biotechnology-driven alternative to chemical synthesis. However, effort is still needed to move from interesting laboratory proof of concept to economically viable biotechnology, and it is increasingly apparent that the intrinsically low catalytic activity of some of these secondary metabolite pathway enzymes, which have evolved over time to satisfy the natural biological functions of these compounds rather than an optimized production logic, will require extensive protein engineering to increase the catalytic potential of these enzymes rather than relying on massive overexpression strategies with inevitable burden effects on cell physiology. Bioprocess development that involves direct revalorization of lignocellulose into high-value products, such as flavors and fragrances products, can further improve the process economics130 though care needs to be taken to not gain in feedstock costs at the expense of additional downstream processing requirements with these less defined substrates. Innovations in downstream processes need to be implemented early with bioprocess development.131 During scale-up, strain stability and heterogeneity often leads to significantly reduced productivity.13,95 Strain stability is improving and population analysis and reverse engineering of robust evolved strains in the bioreactors will provide valuable insights to overcome genetic heterogeneity in industrial fermentations. The fundamental knowledge gained will guide us to better engineer <!-- page 9 continues this paragraph | read_via: text-layer --> the chassis organisms to achieve high “TRYs”. If coupled to “fermentation friendly” strains able to better withstand the inherent stress of large-scale fermentation, the future is promising for an alternative route to producing nature-identical bioresourced flavor and fragrance compounds.

## ■ AUTHOR INFORMATION

<!-- page 9 | read_via: text-layer -->

#### Corresponding Author

Nicholas D. Lindley −Agency for Science, Technology and Research (A*STAR), Singapore, and TBI, Universite de Toulouse, Toulouse, France; orcid.org/0000-0002-9538-1306; Email: nic_lindley@biotrans.a-star.edu.sg

#### Other Authors

Xixian Chen −Agency for Science, Technology and Research (A*STAR), Singapore; orcid.org/0000-0002-0335-2058

Congqiang Zhang −Agency for Science, Technology and Research (A*STAR), Singapore; orcid.org/0000-0003-1070-8806 Complete contact information is available at: https://pubs.acs.org/10.1021/acs.jafc.9b06203

#### Notes

The authors declare no competing financial interest.

## ■ ABBREVIATIONS USED

G3P, glyceraldehype-3-phosphate; DXP, 1-deoxy-D-xylulose-5-phosphate; MEP, 2-C-methylerythritol-4-phosphate; MEC, 2-C-methyl-D-erythritol 2,4-cyclodiphosphate; MVA, mevalonate; MVAP, mevalonate-5-phosphate; ISO, isopentenol; DMAA, dimethylallyl alcohol; IP, isopentenol phosphate; DMAP, dimethylallyl phosphate; IPP, isopentenyl pyrophosphate; DMAPP, dimethylallyl pyrophosphate; GPP, geranyl pyrophosphate; NPP, neryl pyrophosphate; FPP, farnesyl pyrophospahte; GGGPP, geranylgeraynyl pyrophosphate; Dxs, DXP synthase; Dxr, DXP reductoisomerase; IspD, 2-C-methyl-D-erythritol 4-phosphate cytidylyltransferase; IspE, 4-diphosphocytidyl-2-C-methyl-D-erythritol kinase; IspF, 2-C-methyl-D-erythritol 2,4-cyclodiphosphate synthase; IspG, (E)- 4-Hydroxy-3-methyl-but-2-enyl pyrophosphate synthase; IspH, (E)-4-hydroxy-3-methyl-but-2-enyl pyrophosphate reductase; Idi, Isopentenyl diphosphate isomerase; AAT, acetoacetyl-coA thiolase; HMGS, 3-hydroxy-3-methylglutaryl-CoA synthase; HMGR, 3-hydroxy-3-methylglutaryl-CoA reductase; MK, mevalonate-5-kinase; PMK, phosphomevalonate kinase; MVD, mevalonate-5-pyrophosphate decarboxylase; MPD, mevalonate-5-phosphate decarboxylase; PhoN, isopentenol kinase; IPK, isopentenyl kinase; ThiM, prenol kinase; GPPS, GPP synthase; NPPS, NPP synthase; FPPS, FPP synthase; zFPPS, Z,E-FPP synthase; GGPPS, GGPP synthase; CrtZ, β-carotene hydrolylase; CrtW, β-carotene ketolase; CCD, carotenoid cleavage dioxygenase

## ■ REFERENCES

(1) Vickers, C. E.; Williams, T. C.; Peng, B.; Cherry, J. Recent advances in synthetic biology for engineering isoprenoid production in yeast. Curr. Opin. Chem. Biol. 2017, 40, 47−56.

(2) Moser, S.; Pichler, H. Identifying and engineering the ideal microbial terpenoid production host. Appl. Microbiol. Biotechnol. 2019, 103, 5501−5516.

(3) Meléndez-Martínez, A. J.; Mapelli-Brahm, P.; Stinco, C. M. The colourless carotenoids phytoene and phytofluene: from dietary sources to their usefulness for the functional foods and nutricosmetics industries. J. Food Compos. Anal. 2018, 67, 91−103.

(4) Telfer, A. What is beta-carotene doing in the photosystem II reaction centre? Philos. Trans. R. Soc., B 2002, 357 (1426), 1431− 1470.

(5) Harrison, E. H.; Quadro, L. Apocarotenoids: emerging roles in mammals. Annu. Rev. Nutr. 2018, 38, 153−172.

(6) Zhang, C.; Chen, X.; Lindley, N. D.; Too, H.-P. A “plug-n-play” modular metabolic system for the production of apocarotenoids. Biotechnol. Bioeng. 2018, 115 (1), 174−183.

(7) Chen, X.; Shukal, S.; Zhang, C. Integrating enzyme and metabolic engineering tools for enhanced α-ionone production. J. Agric. Food Chem. 2019, 67, 13451.

(8) Aprea, E.; Biasioli, F.; Gasperi, F. Volatile compounds of raspberry fruit: from analytical methods to biological role and sensory impact. Molecules 2015, 20, 2445−2474.

(9) Choi, K. R.; Jang, W. D.; Yang, D.; Cho, J. S.; Park, D.; Lee, S. Y. Systems metabolic engineering strategies: integrating systems and synthetic biology with metabolic engineering. Trends Biotechnol. 2019, 37 (8), 817−837.

(10) Stephanopoulos, G. Synthetic biology and metabolic engineering. ACS Synth. Biol. 2012, 1 (11), 514−525.

(11) Zhang, C. Biosynthesis of Carotenoids and Apocarotenoids by Microorganisms and Their Industrial Potential. In Progress in Carotenoid Research; Zepka, L. Q., Ed.; Interopen, London, U.K., 2018; Chapter 5, pp 85−105.

(12) Zhang, C.; Chen, X.; Zou, R.; Zhou, K.; Stephanopoulos, G.; Too, H.-P. Combining genotype improvement and statistical media optimization for isoprenoid production in E. coli. PLoS One 2013, 8 (10), No. e75164.

(13) Rugbjerg, P.; Sommer, M. O. A. Overcoming genetic heterogeneity in industrial fermentations. Nat. Biotechnol. 2019, 37 (8), 869−876.

(14) Jones, J. A.; Koffas, M. A. G. Optimizing metabolic pathways for the improved production of natural products. In Methods in Enzymology; Synthetic Biology and Metabolic Engineering in Plants and Microbes Part A: Metabolism in Microbes; O’Connor, S. E., Ed.; Academic Press, 2016; Vol. 575, Chapter 8, pp 179−193.

(15) Ajikumar, P. K.; Xiao, W.-H.; Tyo, K. E. J.; Wang, Y.; Simeon, F.; Leonard, E.; Mucha, O.; Phon, T. H.; Pfeifer, B.; Stephanopoulos, G. Isoprenoid pathway optimization for taxol precursor overproduction in Escherichia coli. Science 2010, 330 (6000), 70.

(16) Zhou, K.; Zou, R.; Stephanopoulos, G.; Too, H.-P. Metabolite profiling identified methylerythritol cyclodiphosphate efflux as a limiting step in microbial isoprenoid production. PLoS One 2012, 7 (11), No. e47513.

(17) Chatzivasileiou, A. O.; Ward, V.; Edgar, S. M.; Stephanopoulos, G. Two-step pathway for isoprenoid synthesis. Proc. Natl. Acad. Sci. U. S. A. 2019, 116 (2), 506−511.

(18) Zou, R.; Zhou, K.; Stephanopoulos, G.; Too, H. P. Combinatorial engineering of 1-deoxy-D-xylulose 5-phosphate pathway using cross-lapping in vitro assembly (CLIVA) method. PLoS One 2013, 8 (11), No. e79557.

(19) Li, Q.; Fan, F.; Gao, X.; Yang, C.; Bi, C.; Tang, J.; Liu, T.; Zhang, X. Balanced activation of IspG and IspH to eliminate MEP intermediate accumulation and improve isoprenoids roduction in Escherichia coli. Metab. Eng. 2017, 44, 13−21.

(20) Zhou, K.; Zou, R.; Stephanopoulos, G.; Too, H.-P. Enhancing solubility of deoxyxylulose phosphate pathway enzymes for microbial isoprenoid production. Microb. Cell Fact. 2012, 11, 148.

(21) Kirby, J.; Dietzel, K. L.; Wichmann, G.; Chan, R.; Antipov, E.; Moss, N.; Baidoo, E. E. K.; Jackson, P.; Gaucher, S. P.; Gottlieb, S.; et al. Engineering a functional 1-deoxy-D-xylulose 5-phosphate (DXP) pathway in Saccharomyces cerevisiae. Metab. Eng. 2016, 38, 494−503.

(22) Carlsen, S.; Ajikumar, P. K.; Formenti, L. R.; Zhou, K.; Phon, T. H.; Nielsen, M. L.; Lantz, A. E.; Kielland-Brandt, M. C.; Stephanopoulos, G. Heterologous expression and characterization of bacterial 2-C-methyl-D-erythritol-4-phosphate pathway in Saccharomyces cerevisiae. Appl. Microbiol. Biotechnol. 2013, 97 (13), 5753− 5769.

<!-- page 10 | read_via: text-layer -->

(23) Martin, V. J. J.; Pitera, D. J.; Withers, S. T.; Newman, J. D.; Keasling, J. D. Engineering a mevalonate pathway in Escherichia coli for production of terpenoids. Nat. Biotechnol. 2003, 21 (7), 796−802.

(24) Ro, D.-K.; Paradise, E. M.; Ouellet, M.; Fisher, K. J.; Newman, K. L.; Ndungu, J. M.; Ho, K. A.; Eachus, R. A.; Ham, T. S.; Kirby, J.; et al. Production of the antimalarial drug precursor artemisinic acid in engineered yeast. Nature 2006, 440 (7086), 940−943.

(25) Polakowski, T.; Stahl, U.; Lang, C. Overexpression of a cytosolic hydroxymethylglutaryl-CoA reductase leads to squalene accumulation in yeast. Appl. Microbiol. Biotechnol. 1998, 49 (1), 66− 71.

(26) Redding-Johanson, A. M.; Batth, T. S.; Chan, R.; Krupa, R.; Szmidt, H. L.; Adams, P. D.; Keasling, J. D.; Soon Lee, T.; Mukhopadhyay, A.; Petzold, C. J. Targeted proteomics for metabolic pathway optimization: application to terpene production. Metab. Eng. 2011, 13 (2), 194−203.

(27) Zhu, F.; Zhong, X.; Hu, M.; Lu, L.; Deng, Z.; Liu, T. In vitro reconstitution of mevalonate pathway and targeted engineering of farnesene overproduction in Escherichia coli. Biotechnol. Bioeng. 2014, 111 (7), 1396−1405.

(28) Kazieva, E.; Yamamoto, Y.; Tajima, Y.; Yokoyama, K.; Katashkina, J.; Nishio, Y. Characterization of feedback-resistant mevalonate kinases from the methanogenic archaeons Methanosaeta concilii and Methanocella paludicola. Microbiology 2017, 163 (9), 1283−1291.

(29) Primak, Y. A.; Du, M.; Miller, M. C.; Wells, D. H.; Nielsen, A. T.; Weyler, W.; Beck, Z. Q. Characterization of a feedback-resistant mevalonate kinase from the archaeon Methanosarcina mazei. Appl. Environ. Microbiol. 2011, 77 (21), 7772−7778.

(30) George, K. W.; Thompson, M. G.; Kim, J.; Baidoo, E. E. K.; Wang, G.; Benites, V. T.; Petzold, C. J.; Chan, L. J. G.; Yilmaz, S.; Turhanen, P.; et al. Integrated analysis of isopentenyl pyrophosphate (IPP) toxicity in isoprenoid-producing Escherichia coli. Metab. Eng. 2018, 47, 60−72.

(31) Vinokur, J. M.; Korman, T. P.; Cao, Z.; Bowie, J. U. Evidence of a novel mevalonate pathway in archaea. Biochemistry 2014, 53 (25), 4161−4168.

(32) Hayakawa, H.; Motoyama, K.; Sobue, F.; Ito, T.; Kawaide, H.; Yoshimura, T.; Hemmi, H. Modified mevalonate pathway of the archaeon Aeropyrum pernix proceeds via trans-anhydromevalonate 5phosphate. Proc. Natl. Acad. Sci. U. S. A. 2018, 115 (40), 10034− 10039.

(33) Thomas, S. T.; Louie, G. V.; Lubin, J. W.; Lundblad, V.; Noel, J. P. Substrate specificity and engineering of mevalonate 5-phosphate decarboxylase. ACS Chem. Biol. 2019, 14 (8), 1767−1779.

(34) Clomburg, J. M.; Qian, S.; Tan, Z.; Cheong, S.; Gonzalez, R. The isoprenoid alcohol pathway, a synthetic route for isoprenoid biosynthesis. Proc. Natl. Acad. Sci. U. S. A. 2019, 116 (26), 12810− 12815.

(35) Lund, S.; Hall, R.; Williams, G. J. An artificial pathway for isoprenoid biosynthesis decoupled from native hemiterpene metabolism. ACS Synth. Biol. 2019, 8 (2), 232−238.

(36) Kang, A.; George, K. W.; Wang, G.; Baidoo, E.; Keasling, J. D.; Lee, T. S. Isopentenyl diphosphate (IPP)-bypass mevalonate pathways for isopentenol production. Metab. Eng. 2016, 34, 25−35.

(37) Kang, J.-H.; Gonzales-Vigil, E.; Matsuba, Y.; Pichersky, E.; Barry, C. S. Determination of residues responsible for substrate and product specificity of Solanum habrochaites short-chain cis-prenyltransferases. Plant Physiol. 2014, 164 (1), 80−91.

(38) Akhtar, T. A.; Matsuba, Y.; Schauvinhold, I.; Yu, G.; Lees, H. A.; Klein, S. E.; Pichersky, E. The tomato cis-prenyltransferase gene family. Plant J. 2013, 73 (4), 640−652.

(39) Sallaud, C.; Rontein, D.; Onillon, S.; Jabès, F.; Duffé, P.; Giacalone, C.; Thoraval, S.; Escoffier, C.; Herbette, G.; Leonhardt, N.; et al. A novel pathway for sesquiterpene biosynthesis from Z,Zfarnesyl pyrophosphate in the wild tomato Solanum habrochaites. Plant Cell 2009, 21 (1), 301−317.

(40) Lopez-Gallego, F.; Agger, S. A.; Abate-Pella, D.; Distefano, M. D.; Schmidt-Dannert, C. Sesquiterpene synthases Cop4 and Cop6 from Coprinus cinereus: catalytic promiscuity and cyclization of farnesyl pyrophosphate geometrical isomers. ChemBioChem 2010, 11 (8), 1093−1106.

(41) Cheng, S.; Liu, X.; Jiang, G.; Wu, J.; Zhang, J.; Lei, D.; Yuan, Y.-J.; Qiao, J.; Zhao, G.-R. Orthogonal engineering of biosynthetic pathway for efficient production of limonene in Saccharomyces cerevisiae. ACS Synth. Biol. 2019, 8 (5), 968−975.

(42) Ignea, C.; Raadam, M. H.; Motawia, M. S.; Makris, A. M.; Vickers, C. E.; Kampranis, S. C. Orthogonal monoterpenoid biosynthesis in yeast constructed on an isomeric substrate. Nat. Commun. 2019, 10, 3799.

(43) Tantillo, D. J. Importance of inherent substrate reactivity in enzyme-promoted carbocation cyclization/rearrangements. Angew. Chem., Int. Ed. 2017, 56 (34), 10040−10045.

(44) Vattekkatte, A.; Garms, S.; Brandt, W.; Boland, W. Enhanced structural diversity in terpenoid biosynthesis: enzymes, substrates and cofactors. Org. Biomol. Chem. 2018, 16 (3), 348−362.

(45) Li, Z.; Gao, R.; Hao, Q.; Zhao, H.; Cheng, L.; He, F.; Liu, L.; Liu, X.; Chou, W. K. W.; Zhu, H.; et al. The T296V mutant of amorpha-4,11-diene synthase is defective in allylic diphosphate isomerization but retains the ability to cyclize the intermediate (3R)-nerolidyl diphosphate to amorpha-4,11-diene. Biochemistry 2016, 55 (48), 6599−6604.

(46) Yamada, Y.; Kuzuyama, T.; Komatsu, M.; Shin-Ya, K.; Omura, S.; Cane, D. E.; Ikeda, H. Terpene synthases are widely distributed in bacteria. Proc. Natl. Acad. Sci. U. S. A. 2015, 112 (3), 857−862.

(47) Chow, J.-Y.; Tian, B.-X.; Ramamoorthy, G.; Hillerich, B. S.; Seidel, R. D.; Almo, S. C.; Jacobson, M. P.; Poulter, C. D. Computational-guided discovery and characterization of a sesquiterpene synthase from. Proc. Natl. Acad. Sci. U. S. A. 2015, 112 (18), 5661−5666.

(48) Bian, G.; Han, Y.; Hou, A.; Yuan, Y.; Liu, X.; Deng, Z.; Liu, T. Releasing the potential power of terpene synthases by a robust precursor supply platform. Metab. Eng. 2017, 42, 1−8.

(49) Mischko, W.; Hirte, M.; Fuchs, M.; Mehlmer, N.; Brück, T. B. Identification of sesquiterpene synthases from the basidiomycota Coniophora puteana for the efficient and highly selective β-copaene and cubebol production in E. coli. Microb. Cell Fact. 2018, 17 (1), 164.

(50) Shukal, S.; Chen, X.; Zhang, C. Systematic engineering for high-yield production of viridiflorol and amorphadiene in auxotrophic Escherichia coli. Metab. Eng. 2019, 55, 170−178.

(51) Chen, X.; Zhang, C.; Zou, R.; Zhou, K.; Stephanopoulos, G.; Too, H. P. Statistical experimental design guided optimization of a one-pot biphasic multienzyme total synthesis of amorpha-4,11-diene. PLoS One 2013, 8 (11), No. e79650.

(52) Alonso-Gutierrez, J.; Kim, E.-M.; Batth, T. S.; Cho, N.; Hu, Q.; Chan, L. J. G.; Petzold, C. J.; Hillson, N. J.; Adams, P. D.; Keasling, J. D.; et al. Principal component analysis of proteomics (PCAP) as a tool to direct metabolic engineering. Metab. Eng. 2015, 28, 123−133.

(53) Chen, X.; Zhang, C.; Zou, R.; Stephanopoulos, G.; Too, H.-P. In vitro metabolic engineering of amorpha-4,11-diene biosynthesis at enhanced rate and specific yield of production. ACS Synth. Biol. 2017, 6 (9), 1691−1700.

(54) Chen, X.; Zhang, C.; Too, H.-P. Multienzyme biosynthesis of dihydroartemisinic acid. Molecules 2017, 22 (9), 1422.

(55) Fasan, R. Tuning P450 enzymes as oxidation catalysts. ACS Catal. 2012, 2 (4), 647−666.

(56) Urlacher, V. B.; Makhsumkhanov, A.; Schmid, R. D. Biotransformation of beta-ionone by engineered cytochrome P450 BM-3. Appl. Microbiol. Biotechnol. 2006, 70 (1), 53−59.

(57) Venkataraman, H.; Beer, S. B. A. de; Geerke, D. P.; Vermeulen, N. P. E.; Commandeur, J. N. M. Regio- and stereoselective hydroxylation of optically active α-ionone enantiomers by engineered cytochrome P450 BM3 mutants. Adv. Synth. Catal. 2012, 354 (11− 12), 2172−2184.

<!-- page 11 | read_via: text-layer -->

(58) Biggs, B. W.; Lim, C. G.; Sagliani, K.; Shankar, S.; Stephanopoulos, G.; De Mey, M.; Ajikumar, P. K. Overcoming heterologous protein interdependency to optimize P450-mediated taxol precursor synthesis in Escherichia coli. Proc. Natl. Acad. Sci. U. S. A. 2016, 113 (12), 3209−3214.

(59) Paddon, C. J.; Westfall, P. J.; Pitera, D. J.; Benjamin, K.; Fisher, K.; McPhee, D.; Leavell, M. D.; Tai, A.; Main, A.; Eng, D.; et al. High-level semi-synthetic production of the potent antimalarial artemisinin. Nature 2013, 496 (7446), 528−532.

(60) Zhou, K.; Qiao, K.; Edgar, S.; Stephanopoulos, G. Distributing a metabolic pathway among a microbial consortium enhances production of natural products. Nat. Biotechnol. 2015, 33 (4), 377− 383.

(61) Zhang, C.; Seow, V. Y.; Chen, X.; Too, H.-P. Multidimensional heuristic process for high-yield production of astaxanthin and fragrance molecules in Escherichia coli. Nat. Commun. 2018, 9 (1), 1−12.

(62) Xu, N.; Wei, L.; Liu, J. Recent advances in the applications of promoter engineering for the optimization of metabolite biosynthesis. World J. Microbiol. Biotechnol. 2019, 35 (2), 33.

(63) Zhang, C.; Zou, R.; Chen, X.; Stephanopoulos, G.; Too, H.-P. Experimental design-aided systematic pathway optimization of glucose uptake and deoxyxylulose phosphate pathway for improved amorphadiene production. Appl. Microbiol. Biotechnol. 2015, 99 (9), 3825−3837.

(64) Kosuri, S.; Goodman, D. B.; Cambray, G.; Mutalik, V. K.; Gao, Y.; Arkin, A. P.; Endy, D.; Church, G. M. Composability of regulatory sequences controlling transcription and translation in Escherichia coli. Proc. Natl. Acad. Sci. U. S. A. 2013, 110 (34), 14024−14029.

(65) Patwardhan, R. P.; Lee, C.; Litvin, O.; Young, D. L.; Pe’er, D.; Shendure, J. High-resolution analysis of DNA regulatory elements by synthetic saturation mutagenesis. Nat. Biotechnol. 2009, 27 (12), 1173−1175.

(66) Du, J.; Yuan, Y.; Si, T.; Lian, J.; Zhao, H. Customized optimization of metabolic pathways by combinatorial transcriptional engineering. Nucleic Acids Res. 2012, 40 (18), No. e142.

(67) Redden, H.; Alper, H. S. The development and characterization of synthetic minimal yeast promoters. Nat. Commun. 2015, 6, 7810.

(68) Temme, K.; Zhao, D.; Voigt, C. A. Refactoring the nitrogen fixation gene cluster from. Proc. Natl. Acad. Sci. U. S. A. 2012, 109 (18), 7085−7090.

(69) Temme, K.; Hill, R.; Segall-Shapiro, T. H.; Moser, F.; Voigt, C. A. modular control of multiple pathways using engineered orthogonal T7 polymerases. Nucleic Acids Res. 2012, 40 (17), 8773−8781.

(70) Shi, B.; Ma, T.; Ye, Z.; Li, X.; Huang, Y.; Zhou, Z.; Ding, Y.; Deng, Z.; Liu, T. Systematic metabolic engineering of Saccharomyces cerevisiae for lycopene overproduction. J. Agric. Food Chem. 2019, 67 (40), 11148−11157.

(71) Xie, W.; Ye, L.; Lv, X.; Xu, H.; Yu, H. Sequential control of biosynthetic pathways for balanced utilization of metabolic intermediates in Saccharomyces cerevisiae. Metab. Eng. 2015, 28, 8−18.

(72) Hwang, H. J.; Lee, S. Y.; Lee, P. C. Engineering and application of synthetic Nar promoter for fine-tuning the expression of metabolic pathway genes in Escherichia coli. Biotechnol. Biofuels 2018, 11, 103.

(73) Zhou, P.; Li, M.; Shen, B.; Yao, Z.; Bian, Q.; Ye, L.; Yu, H. Directed coevolution of β-carotene ketolase and hydroxylase and its application in temperature-regulated biosynthesis of astaxanthin. J. Agric. Food Chem. 2019, 67 (4), 1072−1080.

(74) Rajkumar, A. S.; Liu, G.; Bergenholm, D.; Arsovska, D.; Kristensen, M.; Nielsen, J.; Jensen, M. K.; Keasling, J. D. Engineering of synthetic, stress-responsive yeast promoters. Nucleic Acids Res. 2016, 44 (17), No. e136.

(75) Liu, Z.; Zhang, J.; Jin, J.; Geng, Z.; Qi, Q.; Liang, Q. Programming bacteria with lightsensors and applications in synthetic biology. Front. Microbiol. 2018, 9, 2692 DOI: 10.3389/fmicb.2018.02692.

(76) Benzinger, D.; Khammash, M. Pulsatile inputs achieve tunable attenuation of gene expression variability and graded multi-gene regulation. Nat. Commun. 2018, 9 (1), 1−10.

(77) Motta-Mena, L. B.; Reade, A.; Mallory, M. J.; Glantz, S.; Weiner, O. D.; Lynch, K. W.; Gardner, K. H. An optogenetic gene expression system with rapid activation and deactivation kinetics. Nat. Chem. Biol. 2014, 10 (3), 196−202.

(78) Farmer, W. R.; Liao, J. C. Improving lycopene production in Escherichia coli by engineering metabolic control. Nat. Biotechnol. 2000, 18 (5), 533−537.

(79) Dahl, R. H.; Zhang, F.; Alonso-Gutierrez, J.; Baidoo, E.; Batth, T. S.; Redding-Johanson, A. M.; Petzold, C. J.; Mukhopadhyay, A.; Lee, T. S.; Adams, P. D.; et al. Engineering dynamic pathway regulation using stress-response promoters. Nat. Biotechnol. 2013, 31 (11), 1039−1046.

(80) Shen, H.-J.; Cheng, B.-Y.; Zhang, Y.-M.; Tang, L.; Li, Z.; Bu, Y.-F.; Li, X.-R.; Tian, G.-Q.; Liu, J.-Z. Dynamic control of the mevalonate pathway expression for improved zeaxanthin production in Escherichia coli and comparative proteome analysis. Metab. Eng. 2016, 38, 180−190.

(81) Yuan, J.; Ching, C.-B. Dynamic Control of ERG9 Expression for improved amorpha-4,11-diene production in Saccharomyces cerevisiae. Microb. Cell Fact. 2015, 14, 38.

(82) Lu, H.; Villada, J. C.; Lee, P. K. H. Modular metabolic engineering for biobased chemical production. Trends Biotechnol. 2019, 37 (2), 152−166.

(83) Farasat, I.; Kushwaha, M.; Collens, J.; Easterbrook, M.; Guido, M.; Salis, H. M. Efficient search, mapping, and optimization of multi-protein genetic systems in diverse bacteria. Mol. Syst. Biol. 2014, 10 (6), 731.

(84) Nowroozi, F. F.; Baidoo, E. E. K.; Ermakov, S.; Redding-Johanson, A. M.; Batth, T. S.; Petzold, C. J.; Keasling, J. D. Metabolic pathway optimization using ribosome binding site variants and combinatorial gene assembly. Appl. Microbiol. Biotechnol. 2014, 98 (4), 1567−1581.

(85) Bonde, M. T.; Pedersen, M.; Klausen, M. S.; Jensen, S. I.; Wulff, T.; Harrison, S.; Nielsen, A. T.; Herrgård, M. J.; Sommer, M. O. A. Predictable tuning of protein expression in bacteria. Nat. Methods 2016, 13 (3), 233−236.

(86) Jeschek, M.; Gerngross, D.; Panke, S. Rationally reduced libraries for combinatorial pathway optimization minimizing experimental effort. Nat. Commun. 2016, 7, 11163.

(87) Mendez-Perez, D.; Alonso-Gutierrez, J.; Hu, Q.; Molinas, M.; Baidoo, E. E. K.; Wang, G.; Chan, L. J. G.; Adams, P. D.; Petzold, C. J.; Keasling, J. D.; et al. Production of jet fuel precursor monoterpenoids from engineered Escherichia coli. Biotechnol. Bioeng. 2017, 114 (8), 1703−1712.

(88) Zhou, J.; Wang, C.; Yang, L.; Choi, E.-S.; Kim, S.-W. Geranyl diphosphate synthase: an important regulation point in balancing a recombinant monoterpene pathway in Escherichia coli. Enzyme Microb. Technol. 2015, 68, 50−55.

(89) Zhao, J.; Li, Q.; Sun, T.; Zhu, X.; Xu, H.; Tang, J.; Zhang, X.; Ma, Y. Engineering central metabolic modules of Escherichia coli for improving β-carotene production. Metab. Eng. 2013, 17, 42−50.

(90) Weenink, T.; van der Hilst, J.; McKiernan, R. M.; Ellis, T. Design of RNA hairpin modules that predictably tune translation in yeast. Synth. Biol. 2018, 3 (1), ysy019.

(91) Decoene, T.; Peters, G.; De Maeseneire, S. L.; De Mey, M. Toward predictable 5′UTRs in Saccharomyces cerevisiae: development of a YUTR calculator. ACS Synth. Biol. 2018, 7 (2), 622−634.

(92) Willrodt, C.; David, C.; Cornelissen, S.; Bühler, B.; Julsing, M. K.; Schmid, A. Engineering the productivity of recombinant Escherichia coli for limonene formation from glycerol in minimal media. Biotechnol. J. 2014, 9 (8), 1000−1012.

(93) Tashiro, M.; Kiyota, H.; Kawai-Noma, S.; Saito, K.; Ikeuchi, M.; Iijima, Y.; Umeno, D. Bacterial production of pinene by a laboratory-evolved pinene-synthase. ACS Synth. Biol. 2016, 5 (9), 1011−1020.

<!-- page 12 | read_via: text-layer -->

(94) Jiang, G.-Z.; Yao, M.-D.; Wang, Y.; Zhou, L.; Song, T.-Q.; Liu, H.; Xiao, W.-H.; Yuan, Y.-J. Manipulation of GES and ERG20 for geraniol overproduction in Saccharomyces cerevisiae. Metab. Eng. 2017, 41, 57−66.

(95) Park, S. Y.; Binkley, R. M.; Kim, W. J.; Lee, M. H.; Lee, S. Y. Metabolic engineering of Escherichia coli for high-level astaxanthin production with high productivity. Metab. Eng. 2018, 49, 105−115.

(96) Peng, B.; Nielsen, L. K.; Kampranis, S. C.; Vickers, C. E. Engineered protein degradation of farnesyl pyrophosphate synthase is an effective regulatory mechanism to increase monoterpene production in Saccharomyces cerevisiae. Metab. Eng. 2018, 47, 83− 93.

(97) Werner, N.; Ramirez-Sarmiento, C. A.; Agosin, E. Protein engineering of carotenoid cleavage dioxygenases to optimize β-ionone biosynthesis in yeast cell factories. Food Chem. 2019, 299, 125089.

(98) Chen, Y.; Xiao, W.; Wang, Y.; Liu, H.; Li, X.; Yuan, Y. Lycopene overproduction in Saccharomyces cerevisiae through combining pathway engineering with host engineering. Microb. Cell Fact. 2016, 15 (1), 113.

(99) Dueber, J. E.; Wu, G. C.; Malmirchegini, G. R.; Moon, T. S.; Petzold, C. J.; Ullal, A. V.; Prather, K. L. J.; Keasling, J. D. Synthetic protein scaffolds provide modular control over metabolic flux. Nat. Biotechnol. 2009, 27 (8), 753−759.

(100) Young, E. J.; Burton, R.; Mahalik, J. P.; Sumpter, B. G.; Fuentes-Cabrera, M.; Kerfeld, C. A.; Ducat, D. C. Engineering the bacterial microcompartment domain for molecular scaffolding applications. Front. Microbiol. 2017, 8, 1441.

(101) Ye, L.; Zhu, X.; Wu, T.; Wang, W.; Zhao, D.; Bi, C.; Zhang, X. Optimizing the localization of astaxanthin enzymes for improved productivity. Biotechnol. Biofuels 2018, 11 (1), 278.

(102) Kang, W.; Ma, T.; Liu, M.; Qu, J.; Liu, Z.; Zhang, H.; Shi, B.; Fu, S.; Ma, J.; Lai, L. T. F.; et al. Modular enzyme assembly for enhanced cascade biocatalysis and metabolic flux. Nat. Commun. 2019, 10, 4248.

(103) Meadows, A. L.; Hawkins, K. M.; Tsegaye, Y.; Antipov, E.; Kim, Y.; Raetz, L.; Dahl, R. H.; Tai, A.; Mahatdejkul-Meadows, T.; Xu, L.; et al. Rewriting yeast central carbon metabolism for industrial isoprenoid production. Nature 2016, 537 (7622), 694−697.

(104) Li, Y.; Lin, Z.; Huang, C.; Zhang, Y.; Wang, Z.; Tang, Y.-J.; Chen, T.; Zhao, X. Metabolic engineering of Escherichia coli using CRISPR-Cas9 meditated genome editing. Metab. Eng. 2015, 31, 13− 21.

(105) Lian, J.; HamediRad, M.; Hu, S.; Zhao, H. Combinatorial metabolic engineering using an orthogonal tri-functional CRISPR system. Nat. Commun. 2017, 8, 1688.

(106) Gruchattka, E.; Hädicke, O.; Klamt, S.; Schütz, V.; Kayser, O. In silico profiling of Escherichia coli and Saccharomyces cerevisiae as terpenoid factories. Microb. Cell Fact. 2013, 12, 84.

(107) Alper, H.; Miyaoku, K.; Stephanopoulos, G. Construction of lycopene-overproducing E. coli strains by combining systematic and combinatorial gene knockout targets. Nat. Biotechnol. 2005, 23 (5), 612−616.

(108) Gu, C.; Kim, G. B.; Kim, W. J.; Kim, H. U.; Lee, S. Y. Current status and applications of genome-scale metabolic models. Genome Biol. 2019, 20, 121.

(109) Lloyd, C. J.; Ebrahim, A.; Yang, L.; King, Z. A.; Catoiu, E.; O’Brien, E. J.; Liu, J. K.; Palsson, B. O. COBRAme: acomputational framework for genome-scale models of metabolism and gene expression. PLoS Comput. Biol. 2018, 14 (7), No. e1006302.

(110) Wang, H. H.; Isaacs, F. J.; Carr, P. A.; Sun, Z. Z.; Xu, G.; Forest, C. R.; Church, G. M. Programming cells by multiplex genome engineering and accelerated evolution. Nature 2009, 460 (7257), 894−898.

(111) Ronda, C.; Pedersen, L. E.; Sommer, M. O. A.; Nielsen, A. T. CRMAGE: CRISPR optimized MAGE recombineering. Sci. Rep. 2016, 6, 19452.

(112) Barbieri, E. M.; Muir, P.; Akhuetie-Oni, B. O.; Yellman, C. M.; Isaacs, F. J. Precise editing at DNA replication forks enables multiplex genome engineering in eukaryotes. Cell 2017, 171 (6), 1453−1467.

(113) Brennan, T. C. R.; Williams, T. C.; Schulz, B. L.; Palfreyman, R. W.; Krömer, J. O.; Nielsen, L. K. Evolutionary engineering improves tolerance for replacement jet fuels in Saccharomyces cerevisiae. Appl. Environ. Microbiol. 2015, 81 (10), 3316−3325.

(114) Chubukov, V.; Mingardon, F.; Schackwitz, W.; Baidoo, E. E. K.; Alonso-Gutierrez, J.; Hu, Q.; Lee, T. S.; Keasling, J. D.; Mukhopadhyay, A. Acute limonene toxicity in Escherichia coli is caused by limonene hydroperoxide and alleviated by a point mutation in alkylhydroperoxidase AhpC. Appl. Environ. Microbiol. 2015, 81 (14), 4690−4696.

(115) Opgenorth, P. H.; Korman, T. P.; Bowie, J. U. A synthetic biochemistry module for production of bio-based chemicals from glucose. Nat. Chem. Biol. 2016, 12 (6), 393−395.

(116) Ward, V. C. A.; Chatzivasileiou, A. O.; Stephanopoulos, G. Cell free biosynthesis of isoprenoids from isopentenol. Biotechnol. Bioeng. 2019, 116 (12), 3269.

(117) Dudley, Q. M.; Nash, C. J.; Jewett, M. C. Cell-free biosynthesis of limonene using enzyme-enriched Escherichia coli lysates. Synth. Biol. 2019, 4 (1), ysz003.

(118) Wriessnegger, T.; Augustin, P.; Engleder, M.; Leitner, E.; Müller, M.; Kaluzna, I.; Schürmann, M.; Mink, D.; Zellnig, G.; Schwab, H.; et al. Production of the sesquiterpenoid (+)-nootkatone by metabolic engineering of Pichia pastoris. Metab. Eng. 2014, 24, 18− 29.

(119) Han, G. H.; Kim, S. K.; Yoon, P. K.-S.; Kang, Y.; Kim, B. S.; Fu, Y.; Sung, B. H.; Jung, H. C.; Lee, D.-H.; Kim, S.-W.; Lee, S.-G. Fermentative production and direct extraction of (−)-α-bisabolol in metabolically engineered Escherichia coli. Microb. Cell Fact. 2016, 15 (1), 185.

(120) Zhang, C.; Chen, X.; Stephanopoulos, G.; Too, H.-P. Efflux transporter engineering markedly improves amorphadiene production in Escherichia coli. Biotechnol. Bioeng. 2016, 113 (8), 1755−1763.

(121) Doshi, R.; Nguyen, T.; Chang, G. Transporter-mediated biofuel secretion. Proc. Natl. Acad. Sci. U. S. A. 2013, 110 (19), 7642− 7647.

(122) Gallego-Jara, J.; de Diego, T.; del Real, Á.; Écija-Conesa, A.; Manjón, A.; Cánovas, M. Lycopene overproduction and in situ extraction in organic-aqueous culture systems using a metabolically engineered Escherichia coli. AMB Express 2015, 5, 65.

(123) Wu, T.; Ye, L.; Zhao, D.; Li, S.; Li, Q.; Zhang, B.; Bi, C.; Zhang, X. Membrane Engineering - A novel strategy to enhance the production and accumulation of β-carotene in Escherichia coli. Metab. Eng. 2017, 43, 85−91.

(124) Wu, T.; Li, S.; Ye, L.; Zhao, D.; Fan, F.; Li, Q.; Zhang, B.; Bi, C.; Zhang, X. Engineering an Artificial membrane vesicle trafficking system (AMVTS) for the excretion of β-carotene in Escherichia coli. ACS Synth. Biol. 2019, 8 (5), 1037−1046.

(125) Ma, T.; Shi, B.; Ye, Z.; Li, X.; Liu, M.; Chen, Y.; Xia, J.; Nielsen, J.; Deng, Z.; Liu, T. Lipid engineering combined with systematic metabolic engineering of Saccharomyces cerevisiae for high-yield production of lycopene. Metab. Eng. 2019, 52, 134−142.

(126) Özaydın, B.; Burd, H.; Lee, T. S.; Keasling, J. D. Carotenoid-based phenotypic screen of the yeast deletion collection reveals new genes with roles in isoprenoid production. Metab. Eng. 2013, 15, 174−183.

(127) Frazão, C. R.; Maton, V.; François, J. M.; Walther, T. Development of a metabolite sensor for high-throughput detection of aldehydes in Escherichia coli. Front. Bioeng. Biotechnol. 2018, 6, 118.

(128) Westfall, P. J.; Pitera, D. J.; Lenihan, J. R.; Eng, D.; Woolard, F. X.; Regentin, R.; Horning, T.; Tsuruta, H.; Melis, D. J.; Owens, A.; et al. Production of amorphadiene in yeast, and its conversion to dihydroartemisinic acid, precursor to the antimalarial agent artemisinin. Proc. Natl. Acad. Sci. U. S. A. 2012, 109 (3), E111−E118.

(129) Larroude, M.; Celinska, E.; Back, A.; Thomas, S.; Nicaud, J.-M.; Ledesma-Amaro, R. A synthetic biology approach to transform Yarrowia lipolytica into a competitive biotechnological producer of βcarotene. Biotechnol. Bioeng. 2018, 115 (2), 464−472.

<!-- page 13 | read_via: text-layer -->

(130) Zhang, C.; Too, H.-P. Revalorizing Lignocellulose for the production of natural pharmaceuticals and other high value bioproducts. Curr. Med. Chem. 2019, 26 (14), 2475−2484.

(131) Lukin, I.; Jach, G.; Wingartz, I.; Welters, P.; Schembecker, G. Recovery of natural α-ionone from fermentation broth. J. Agric. Food Chem. 2019, 67, 13412.
