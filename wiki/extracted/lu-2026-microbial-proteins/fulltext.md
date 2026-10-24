# Full text — lu-2026-microbial-proteins

Source file: `alternative proteins for food.pdf`. Page markers give the 1-based PDF page index. DRAFT built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2); reading order, headings, captions and hyphenation are mechanical and must be checked (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

Comprehensive Reviews in Food Science and Food Safety

COMPREHENSIVE REVIEW

## Microbial Production of Alternative Proteins for Food Applications: Advances, Industrial Challenges, and Regulatory Status

Zewei Lu1 Zhuoer Chen1 Dianqi Yang1 Akhmad Awaludin Agustiar1 Kailin Li2 Hua Cai2 Zhenni Zhu2

Xiaoqiang Ma1

1 Department of Food Science and Technology, School of Agriculture and Biology, Shanghai Jiao Tong University, Shanghai, China 2 Division of Health Risk Factors Monitoring and Control, National Health Commission Specialty Laboratory of Food Safety Risk Assessment and Standard Development, Shanghai Municipal Center for Disease Control and Prevention, Shanghai, China

Correspondence: Zhenni Zhu (zhuzhenni@scdc.sh.cn) Xiaoqiang Ma (xq_ma@sjtu.edu.cn)

Received: 17 December 2025 Revised: 10 April 2026 Accepted: 10 July 2026

Keywords: alternative proteins | fermentation optimization | food safety | genome editing | metabolic engineering | microbial production

ABSTRACT The escalating global population and the environmentally inefficient nature of livestock-based protein production are intensifying demand for sustainable and scalable protein alternatives. Microbial biosynthesis, employing engineered cell factories, represents a pivotal strategy for producing functional proteins with a reduced ecological footprint. This review comprehensively examines the biosynthesis of alternative proteins (APs) via microbial precision fermentation, encompassing diverse categories including coloring proteins, flavoring and taste proteins, structuring and texturizing proteins, nutritional and functional proteins, food processing and enabling proteins, and special functional proteins. Enabling technologies, from fermentation feedstock and microbial host selection to genome/metabolic engineering, bioprocess optimization via response surface methodology/artificial neural networks, and downstream purification, are critically analyzed. Emerging strategies demonstrate substantial progress in enhancing microbial titers, achieving functional mimicry, and advancing regulatory readiness. However, persistent challenges include precise flavor replication, nutritional completeness, and food safety concerns such as allergenicity and process contaminants. Potential solutions, including advanced metabolic engineering, refined protein extraction, biocontainment strategies, and transparent regulatory frameworks, are discussed. By integrating technological innovation with targeted application mapping and regulatory foresight, this review outlines a roadmap toward scalable, safe, and functionally robust microbial AP platforms, thereby contributing to the transition toward a sustainable food system.

### 1 Introduction

#### 1.1 The Growing Demand for Sustainable Protein Alternatives

Global population growth and rising incomes are driving unprecedented demand for protein, with the world population projected to exceed 9.7 billion by 2050 (FAO 2017; UN 2019). Conventional livestock-based systems face substantial environmental and resource constraints: livestock occupy 83% of agricultural land but supply only 37% of dietary protein and 18% of calories (Poore and Nemecek 2018). Agriculture is linked to ∼ 80% of global deforestation, including ∼ 1.11 million hectare lost annually in the Brazilian Amazon between 2019 and 2020, largely due to cattle and soybean expansion, thereby converting carbon sinks into sources of methane and carbon dioxide (CO2; Qin <!-- page 2 continues this paragraph | read_via: text-layer --> et al. 2021). Livestock production also contributes to critical water stress, with agricultural irrigation accounting for ∼ 70% of global freshwater withdrawals, alongside concerns regarding antibiotics, hormones, and pesticide pollution (Leng and Hall 2021). These pressures, combined with increasing interest in ethical and animal-free products (Frank et al. 2022), highlight the urgency of developing sustainable protein alternatives (Figure 1).

All rights reserved, including rights for text and data mining and training of artificial intelligence technologies or similar technologies. © 2026 Institute of Food Technologists R ⃝.

Comprehensive Reviews in Food Science and Food Safety, 2026; 25:e70584 https://doi.org/10.1111/1541-4337.70584

<!-- page 2 | read_via: text-layer -->

> **FIGURE 1.** Microbial precision fermentation of alternative proteins as a sustainable strategy to mitigate environmental impacts of livestock production under global population pressure. (a) Global population growth and the inefficiency of conventional protein production systems. (b) Socioenvironmental impacts of traditional livestock farming. (c) Microbial precision fermentation of alternative proteins as a promising solution. Pictures involved in this part are designed by BioGDP. → `figures/fig-1.md`

In response, cell-based food production has emerged as a promising strategy to address the growing global demand for sustainable protein sources (Teng et al. 2021). This approach involves cultivating animal-, plant-, or microbial-derived cells under controlled conditions to produce food products, ingredients, or additives that are nutritionally and sensorially comparable to conventional animal-based foods such as meat, poultry, seafood, dairy, and eggs (FAO and WHO 2024). Among emerging approaches, microbial precision fermentation (PF) offers notable advantages, using engineered bacteria, yeasts, or fungi as cellular factories to produce alternative proteins (APs), enzymes, vitamins, and other bioactives with high efficiency and substantially lower ecological footprint (FAO and WHO 2024; Linder 2023; Mattick 2018).

#### 1.2 Significance of Precision Fermentation-Derived Alternative Proteins

APs encompass a diverse range of products derived from different sources and production platforms. These include plant-based meat analogs formulated primarily from plant proteins such as soy, pea, or wheat; cultivated meat produced by culturing animal cells under controlled conditions; insect-based proteins; and microbial-derived proteins. It is worth noting that, while microbial fermentation broadly encompasses the diverse ways microorganisms are harnessed to produce biomass, metabolites, or proteins, PF refers specifically to systems in which genetically modified microorganisms (GMMs) are deployed as precise cellular factories for the targeted synthesis of high-value functional ingredients. Accordingly, PF-derived APs represent a distinct category within the microbial-derived landscape, enabling the production of specific functional ingredients, including color-, flavor-, texture-, and nutrition-related proteins, with high purity and efficiency (Figure 2). Their rapid market expansion is driven by technological progress, changing consumer preferences, and supportive policy landscapes (Frank et al. 2022). Compared with livestock production, PF markedly reduces water, land, and energy use while enabling short production cycles and resilience to climate or supply-chain disruptions (Figure 1). Continued advancements in metabolic engineering and process optimization will further enhance its role in addressing global food security and environmental sustainability (Tuomisto and Teixeira de Mattos 2011). However, scaling from laboratory to industrial production faces challenges, including process optimization, scalability, and the need for robust safety and regulatory frameworks for genetically modified products (Linder 2023). Despite the growing promise of PF-derived APs, a critical gap remains: the lack of an integrated perspective that connects technological advances with industrial scalability and regulatory preparedness. Addressing this gap is the central challenge of this review. As a strategy to decouple protein supply from livestock, PF-derived APs provide <!-- page 3 continues this paragraph | read_via: text-layer --> a promising pathway toward sustainable, resilient food systems. Accordingly, this review is structured to systematically summarize recent technological advances, representative case studies, key bottlenecks and potential solutions, and the regulatory and application challenges associated with introducing PF-derived APs into food supply chains, with the goal of offering both scientific and policy insight.

<!-- page 3 | read_via: text-layer -->

> **FIGURE 2.** Classification and applications of precision fermentation-derived alternative proteins in food product development. Common ingredients of current alternative proteins can be divided into six groups, including coloring proteins, flavoring and taste proteins, structuring and texturizing proteins, nutritional and functional proteins, processing and enabling proteins, and special functional proteins. Pictures of food products are designed by BioGDP. The sequences of proteins used were obtained from NCBI and modeled by SWISS-MODEL. Hemoglobin (PDB:1QPW); myoglobin (NCBI: NP_776306.1); phycocyanin (PDB: 1HA7); beefy–meaty peptide (Wu 2020); monellin (PDB: 8ZXV); casein (NCBI: AAA30431.1); elastin-like polypeptide (sequence: (VPGVG)60); collagen (NCBI: BAA04809.1); lactoferrin (NCBI: AAA31059.1); lysozyme (NCBI: CAA32175.1); silk protein (NCBI: AAL32472.1); resilin-like protein (Homma et al. 2023); protease (NCBI: ARU37323.1); lipase (NCBI: KAJ8056681.1); amylase (NCBI: AAA72035.1). → `figures/fig-2.md`

### 2 Microbial Precision Fermentation of Alternative Proteins

Enabled by genomic/metabolic engineering and synthetic biology, microbial PF of APs has emerged as a transformative technology in the food industry. This approach addresses the environmental and ethical challenges of conventional protein <!-- page 4 continues this paragraph | read_via: text-layer --> production by leveraging engineered microorganisms to synthesize key proteins, including coloring, flavoring, structuring, nutritional/functional, processing/enabling, and specialty proteins (Figure 2).

<!-- page 4 | read_via: text-layer -->

#### 2.1 Coloring Proteins

Color-imparting proteins enhance the visual appeal of food products, particularly plant-based meat and dairy analogs, aligning with consumer demand for natural, safe colorants. Microbial PF enables the production of hemoglobin (Hb), myoglobin, and phycocyanin, each with unique structural and functional properties (Figure 2).

##### 2.1.1 Hemoglobin

Hb, a heme-containing protein, imparts meat-like color and flavor to plant-based foods. To date, 15 Hb variants have been successfully expressed in various microbial systems (Zhao et al. 2021). Notably, Kluyveromyces marxianus achieved the highest reported intracellular soybean leghemoglobin (S-Hb) titer of 7270 mg/L, along with a heme content of 66.32 mg/L, through the integration of heme biosynthesis modules via yeast artificial chromosomes and the deletion of genes of lsc1 and ssn3 (Tian et al. 2024). In Pichia pastoris, secretory S-Hb production reached 1100 mg/L using a mutated α-Mat signal peptide (V50A) and optimized methanol feeding. Further enhancements via the μ-STAT strategy and double-copy integration increased the titer to 6000 mg/L (Chen et al. 2025). Additionally, Saccharomyces cerevisiae has been engineered to express human, porcine, and bovine Hbs, achieving titers of 174.2, 258.2, and 203.9 mg/L, respectively (Liu et al. 2025; Xue et al. 2023). Moreover, clover Hb has been successfully expressed in Corynebacterium glutamicum, achieving a titer of 1120 mg/L (Wang, Yin, et al. 2025). Recently, another plant-derived Hb from Vigna angularis has been successfully expressed in P. pastoris and K. marxianus with the titers of 117.7 mg/L and 48.4 mg/L (Lu et al. 2025, 2026), expanding the sources of Hb that can be produced by the food-grade engineered yeasts. In another study, a patented method for Vitreoscilla Hb production in P. pastoris reached 17.8 nmol/g DCW, with genetic optimizations enabling scalable manufacturing (Table 1; Wu et al. 2012). Impossible Foods Inc. developed a commercial application by engineering a P. pastoris strain with the PAOX1 promoter for high-yield production of S-Hb. Following cell lysis, ultrafiltration yields S-Hb with > 65% purity. The company conducted comprehensive safety assessments, including allergenicity and toxicological testing, to validate the product’s safety (Reyes et al. 2021). With US Food and Drug Administration (FDA) approval (GRAS Notice (GRN) No. 737), Impossible Foods incorporates 0.8% S-Hb into its “Impossible Burgers” to replicate the color, flavor, and juiciness characteristic of traditional meat products (Shankar and Hoyt 2016). Beyond plant-based meat additives, Hb serves multiple functional roles. It can replace nitrites in plant-based and cured meats, improving both safety and sensory properties (Hammad et al. 2017). Its natural red hue also makes it an effective pigment for beverages, while its bioavailable heme iron offers potential benefits for anemia treatment. When combined with flavor peptides and vitamins, Hb enables plant-based meats to closely mimic the taste, texture, and nutritional profile of conventional meat products (Figure 2; Saravanan et al. 2024).

##### 2.1.2 Myoglobin

Myoglobin, a monomeric heme protein belonging to the globin superfamily, plays a crucial role in oxygen storage in muscle tissues. Recent advances in microbial PF have enabled its production for plant-based meat applications, offering sustainable alternatives to conventional animal-derived products. In S. cerevisiae, researchers achieved expression of codon-optimized porcine and bovine myoglobin genes under the GAL1 promoter, yielding 85.9 mg/L and 68.9 mg/L respectively. This was accomplished through δ-aminolevulinic acid supplementation and HEM1 gene overexpression to enhance heme biosynthesis. The recombinant proteins demonstrated functional oxygen-binding capacity and meat-like coloration properties (Xue et al. 2023). More recently, engineered C. glutamicum strains have shown improved production capabilities, reaching 560 mg/L (bovine) and 1140 mg/L (porcine) myoglobin through optimized heme biosynthesis pathways (Table 1; Wang, Yin, et al. 2025). The commercial potential of this technology was realized when Motif FoodWorks obtained Generally Recognized as Safe (GRAS) status (GRAS Notice (GRN) No. 1001) in 2021 for their P. pastoris -derived bovine myoglobin. In practical applications, this recombinant protein enhanced plant-based beef patties by providing a 3.5-fold increase in color intensity and improved flavor profiles comparable to conventional meat products (Hargrove et al. 1997). Beyond its role in meat analogs, myoglobin also serves as a natural alternative to synthetic colorants and nitrites, improving food safety and consumer acceptance. Its oxygen-binding properties contribute to nutritional benefits, such as bioavailable iron, supporting applications in fortified foods (Figure 2; Zhu et al. 2024).

##### 2.1.3 Phycocyanin

Phycocyanin, the characteristic blue pigment of cyanobacteria and algae such as Arthrospira platensis, consists of apo-proteins covalently bound to phycocyanobilin chromophores (Eriksen 2008). Recent advances in microbial PF have significantly improved yields, for example, recombinant allophycocyanin reached 3520 mg/L in Escherichia coli using glucose-fed fermentation (Ge et al. 2005). Meanwhile, a two-stage cultivation strategy with Spirulina subsalsa, first maximizing biomass at 35◦C, then inducing phycocyanin synthesis under green light, achieved a productivity of 70 mg/L per day (Table 1; Jiang et al. 2023). While Japan already permits phycocyanin as a natural food colorant, regulatory approval in the EU remains pending. Instead, its nutraceutical applications are gaining traction due to its potent antioxidant properties, positioning it as a functional ingredient in health foods (Figure 2).

The three coloring proteins have been produced across diverse microbial hosts with distinct advantages in scalability, industrial feasibility, post-translational modifications (PTMs), and regulatory acceptance. P. pastoris is an industrially validated host, achieving high-yield secretory production of heme proteins (up to 6000 mg/L) with FDA approval and commercial success (Chen et al. 2025; Reyes et al. 2021). K. marxianus achieved the highest <!-- page 8 continues this paragraph | read_via: text-layer --> intracellular titer of Hb (7270 mg/L) but requires cell disruption (Tian et al. 2024). C. glutamicum, a GRAS bacterium, achieved promising Hb titers with simplified PTMs (Wang, Yin, et al. 2025). Overall, the choice of host system depends on balancing yield, downstream processing complexity, PTM requirements, and regulatory considerations.

<!-- page 5 | read_via: text-layer -->

<!-- page 6 | read_via: text-layer -->

<!-- page 7 | read_via: text-layer -->

<!-- page 8 | read_via: text-layer -->

> **TABLE 1.** Overview of microbial biosynthesis strategies and production metrics for precision fermentation-derived alternative proteins. → `tables/table-1.md`

> **TABLE 1.** (Continued) → `tables/table-1.md`

> **TABLE 1.** (Continued) → `tables/table-1.md`

#### 2.2 Flavoring and Taste Proteins

Flavor-enhancing proteins represent a promising class of natural compounds that modulate taste perception through specific interactions with human taste receptors. These proteins offer significant advantages as low-calorie alternatives to synthetic flavorants, with applications spanning sweeteners, umami enhancers, and sourness modulators (Figure 2).

##### 2.2.1 Sweet-Tasting Proteins

Sweet-tasting proteins have attracted particular attention for their ability to activate the T1R2/T1R3 receptor complex while providing intense sweetness with minimal caloric impact (Sharififar et al. 2022). Several sweet-tasting proteins have achieved regulatory approval and commercial success. Thaumatin, from Thaumatococcus daniellii, is a 207-amino-acid protein (∼ 22 kilodaltons [kDa]) stabilized by eight disulfide bonds, conferring exceptional thermal and pH stability. With a sweetness potency 2000–3000 times that of sucrose, it is widely used as a flavor enhancer (Kaneko and Kitabatake 2001). Its production methodologies have undergone substantial evolution, particularly accelerated by recent advances in microbial PF. P. pastoris expression systems employing multicopy vectors have achieved a titer of 300 mg/L (Masuda et al. 2010), while Aspergillus awamori strains engineered with BiPA chaperone overexpression demonstrated 2–2.5-fold increases in secretion efficiency (Table 1; Lombraña et al. 2004). It has received FDA GRAS status in 2018 (GRAS Notice (GRN) No. 738).

Monellin from Dioscoreophyllum cumminsii comprises two noncovalently linked chains (44 and 50 amino acids) with a sweetness potency ∼ 3000 times that of sucrose (Zhao et al. 2018). The development of a single-chain variant enabled efficient expression in food-grade S. cerevisiae (675 mg/L) and P. pastoris (2620– 2710 mg/L; Jia et al. 2017; Liu et al. 2015), with the latter benefiting from refined induction strategies that improved carbon partitioning (Table 1). The FDA granted GRAS status to recombinant monellin (GRAS Notice (GRN) No. 1183) in 2024 following comprehensive safety assessments, clearing its use in various low-calorie products.

Brazzein, the intensely sweet protein from Pentadiplandra brazzeana, has emerged as one of the most promising natural sweeteners. This compact 54-amino-acid protein (6.5 kDa) owes its remarkable stability to four disulfide bonds while delivering 500–2000 times the sweetness of sucrose (Nagata et al. 2013). Its production has seen particularly impressive advances. Recent production breakthroughs include Kluyveromyces lactis systems achieving a titer of 107 mg/L through optimized growth media (Park et al. 2021). Even more impressive, P. pastoris engineered with specialized expression cassettes reached 639.11 mg/L in 5 L <!-- page 9 continues this paragraph | read_via: text-layer --> bioreactors—the highest titer reported to date (Rong et al. 2025). Notably, it received GRAS status (GRAS Notice (GRN) No. 1142) in 2024 for use in beverages, candies, and baked goods (Table 1).

<!-- page 9 | read_via: text-layer -->

> **TABLE 1.** (Continued) → `tables/table-1.md`

Other sweet proteins demonstrate equally appealing properties. Miraculin from Synsepalum dulcificum exhibited a remarkable taste transformation: converting sour flavor to sweet below pH 6.5 (Kurihara 1992). The 24.6 kDa glycoprotein has been successfully produced in Aspergillus oryzae at 2 mg/L while maintaining its pH-dependent activity (Table 1; Ito et al. 2007). Similarly intriguing is curculin from Curculigo latifolia, a 12.4 kDa dimer that both sweetens and modulates sourness (Kurihara 1992). Researchers achieved 2.0 mg/L production in A. oryzae through sophisticated coexpression strategies involving glycosylated subunits and UPR modulation (Table 1; Nakajima et al. 2006).

##### 2.2.2 Umami-Enhancing Proteins

Umami-enhancing proteins and peptides activate the taste-receptor heterodimer T1R1/T1R3, generating a characteristic savoury profile (Li et al. 2002). They include glutamate-enriched peptides and nucleotide complexes naturally present in animal tissues, plants, and fermented foods. Traditional sources include fish-derived peptides such as anserine and balenine from tuna and bonito, short glutamate- or aspartate-rich sequences (2– 10 amino acids) widely utilized in seafood flavor formulations (Yang et al. 2022). Plant foods such as tomato and mushroom contribute abundant glutamate and guanosine monophosphate respectively (Ninomiya 2002), while fermented products (e.g., soy sauce and miso) develop umami attributes via proteolytic liberation of glutamate and savoury peptides (Zhuang et al. 2016).

Microbial PF remains comparatively limited but demonstrates industrial promise. In Bacillus subtilis, a self-inducible PsrfA promoter enabled multicopy expression of the beefy–meaty peptide with 3160 mg/L in fed-batch fermentation (Wu 2020), while P. pastoris GS115 achieved approximately 160 mg/L through cassette integration at the alcohol oxidase 1 locus (Wang et al. 2011). These peptides offer natural and sustainable alternatives to synthetic flavoring, and ongoing strategies, including low-cell-density induction, chaperone coexpression, and fermentation optimization, are expected to raise titers and facilitate regulatory acceptance of genetically modified production systems.

P. pastoris is the preferred host for sweet-tasting proteins, achieving the highest titers for monellin (2710 mg/L) and brazzein (639.11 mg/L) with FDA GRAS approval (Jia et al. 2017; Rong et al. 2025). Aspergillus species are suited for glycosylated proteins like miraculin but yield low titers (2 mg/L; Ito et al. 2007). B. subtilis achieved exceptional titers for umami peptides (3160 mg/L; Wu 2020). Regulatory acceptance is established for P. pastoris -derived thaumatin, monellin, and brazzein. Overall, P. pastoris offers the best balance of high productivity, scalability, and regulatory precedent for flavoring and taste protein production.

#### 2.3 Structuring and Texturizing Proteins

Structuring and texturizing proteins play a pivotal role in defining the mechanical properties of foods, including texture, elasticity, and gelation behavior. PF has emerged as a powerful platform for the recombinant production of key structural proteins such as caseins, collagen, and engineered elastin-like polypeptides (ELPs), enabling the design of customized food matrices with tailored functional properties. These recombinant proteins are being leveraged to engineer sophisticated food complexs, such as imparting meat-like fibrousness and juiciness to plant-based analogs, constructing biomimetic scaffolds for cellular organization in cultivated meat, and forming high-strength, tunable gels that serve as versatile platforms for novel vegan foods and fat replacers (Figure 2).

##### 2.3.1 Caseins

Caseins (α-, β-, and κ-casein) are the major structural proteins in bovine milk and are essential for gel formation and elasticity in dairy applications, particularly cheese. Recombinant production has been demonstrated in several microbial systems. P. pastoris driven by the alcohol oxidase 1 promoter produced bovine β-casein at 700–1000 mg/L, although largely intracellular; introducing an N-linked glycosylation site added approximately 3.6 kDa of glycan without affecting phosphorylation (Choi and Jiménez-Flores 1996, 2001). In S. cerevisiae, wild-type β-casein was expressed at around 10 mg/L and exhibited O-glycosylation of about 7 kDa (Jimenez-Flores et al. 1990). More recently, E. coli BL21 cultivated in artificial wheat-straw hydrolysate produced bovine αS1-casein at 1130 mg/L (Wang et al. 2021), whereas a genome-reduced B. subtilis strain produced 56.9 mg/L under high-cell-density fed-batch conditions (Biermann et al. 2025). Commercially, PF-based companies including Perfect Day and New Culture are advancing recombinant caseins toward animal-free dairy products, although GRAS approval in the United States for PF-derived casein remains pending (GRAS Notice (GRN) No. 1228; Geistlinger et al. 2022). Despite these advances, replicating native mammalian casein-micelle architecture continues to be a major barrier for full dairy functionality.

##### 2.3.2 Collagen and Gelatin

Collagen and its derivative gelatin are essential structural proteins widely used in biomedical materials, food, and cosmetic industries due to their unique gelling, binding, and film-forming properties. Traditional extraction from animal tissues (porcine, bovine, or rodent sources) presents challenges including time-consuming processes, batch-to-batch variability, and potential viral contamination, which limit product consistency and application scope (Zhao et al. 2023).

Substantial progress has been achieved using engineered microbial systems. In prokaryotic expression, optimized fed-batch cultivation of recombinant E. coli BL21 demonstrated that controlling specific growth rates critically influences human-like collagen production. The highest product concentration of 13,600 mg/L was achieved at a growth rate of 0.15 h− 1, with a corresponding productivity of 570 mg/L/h, while both lower (0.1 h− 1) and higher (0.25 h− 1) rates resulted in reduced yields and increased acetate accumulation (Fan et al. 2005). In eukaryotic systems, P. pastoris GS115 has been successfully engineered for high-level secretory production of full-length human collagen α1(III) chain <!-- page 10 continues this paragraph | read_via: text-layer --> (COL3A1). Through integration of the human COL3A1 cDNA into the pPIC9K expression vector, the recombinant system achieved secretion of unhydroxylated COL3A1 at concentrations reaching 4680 mg/L, with the protein exhibiting an apparent molecular mass of approximately 130 kDa (Table 1). A four-step purification protocol yielded COL3A1 at > 90% purity, and biological characterization confirmed its ability to effectively promote Baby hamster kidney (BHK21) cell proliferation at low concentrations, supporting its suitability for biomedical applications (Li et al. 2015). It is also noteworthy that recombinant collagen produced by E. coli has successfully attained regulatory approvals for specific applications (GRAS Notice (GRN) No. 1171). Collectively, these advances illustrate the growing industrial feasibility of PF collagen and highlight its potential as a sustainable alternative to animal-derived sources.

<!-- page 10 | read_via: text-layer -->

Collagen and its derivative gelatin exhibit excellent gel-forming ability, with gelatin forming thermal-reversible gels (melting < 37◦C) that provide melt-in-the-mouth texture and fat-like mouthfeel, ideal for confectionaries, surimi, and dairy products. Their strong water-binding capacity improves juiciness in muscle foods and reduces drip loss in frozen products. As emulsifiers and stabilizers, they lower interfacial tension and stabilize foams, enhancing texture in ice cream and aerated confectionaries. Their fining ability clarifies beverages by binding polyphenols. Pathways to value chain integration include fat replacement in low-fat burgers and sausages, texture improvement in plant-based analogs, and active packaging via edible films and coatings (Ahmad et al. 2024). With established regulatory acceptance and scalable production, collagen and gelatin serve as functional ingredients that enhance sensory attributes, product stability, and shelf life across diverse food applications.

##### 2.3.3 Elastin-Like Polypeptides

ELPs represent a class of genetically engineered biopolymers characterized by repetitive amino-acid sequences that exhibit unique thermoresponsive behavior through inverse transition cycling (ITC). These biomaterials have attracted significant interest for biomedical applications due to their exceptional biocompatibility, tunable physicochemical properties, and ability to undergo reversible phase separation in response to environmental stimuli. However, the transition from laboratory research to industrial-scale production has been hindered by limitations in both expression and purification efficiency. Recent technological advances have addressed these challenges through the development of an integrated bioprocessing platform for recombinant human ELP (rhELP) production. Using engineered E. coli as an expression host, systematic optimization of induction parameters, including temperature, optical density (OD600), and inducer concentration, through response surface methodology (RSM) initially achieved a shake-flask titer of 990 mg/L. Subsequent scale-up to automated bioreactor systems (5 L, 200 L, and 500 L) employing high-cell-density fermentation strategies further enhanced production, with rhELP titers exceeding 5000 mg/L, demonstrating robust scalability compatible with industrial manufacturing requirements (Table 1; Xiong et al. 2025).

ELP is an important extracellular matrix protein that collaborates with collagen to maintain skin elasticity and firmness. Its synthesis declines with age, leading to elastic fiber degradation, skin laxity, and wrinkle formation. Ultraviolet radiation exacerbates elastin degradation, accelerating skin aging. Maintaining adequate elastin levels is essential for delaying aging signs and preserving skin physiological functions. Currently, elastin is widely used in antiaging cosmetics (Lei et al. 2025). Given its role in promoting skin elasticity and combating aging, elastin holds potential as a functional food ingredient in nutricosmetics. Incorporating bioactive ELP into beverages, supplements, or functional foods could support endogenous elastin synthesis, improve skin hydration and elasticity, and provide antiaging benefits from within. This aligns with the growing consumer demand for ingestible beauty products. However, challenges remain in achieving oral bioavailability, maintaining bioactivity during processing, and establishing regulatory frameworks for such functional ingredients (Lei et al. 2025).

The structuring and texturizing proteins have also been produced across diverse microbial hosts with distinct trade-offs in scalability, PTMs, and regulatory acceptance. P. pastoris achieved 700–1000 mg/L for β-casein and 4680 mg/L for human collagen, offering secretory expression and eukaryotic PTMs (Li et al. 2015; Choi and Jiménez-Flores 1996), while E. coli demonstrated the high titers for collagen (13,600 mg/L) and ELPs (> 5000 mg/L) with robust scalability, though lacking eukaryotic PTMs (Fan et al. 2005; Xiong et al. 2025). B. subtilis and S. cerevisiae yielded lower titers for caseins (Biermann et al. 2025; Wang et al. 2021). Regulatory acceptance remains nascent: recombinant collagen has obtained GRAS status, while PF-derived casein is pending. Overall, E. coli offers superior titers and scalability for nonglycosylated structural proteins, while P. pastoris is preferred when PTMs are required.

#### 2.4 Nutritional and Functional Proteins

Nutritional proteins improve dietary quality and contribute to health promotion through immune, digestive, and protective functions. Representative examples include human milk proteins, digestive enzymes, and bioactive peptides with antioxidant or antimicrobial properties.

##### 2.4.1 Lactoferrin

Lactoferrin, an 80 kDa iron-binding glycoprotein with 703 amino acids, is abundant in biological fluids like milk, serum, and tears, playing key roles in innate immunity and iron regulation (Cui et al. 2022). Microbial PF systems have achieved impressive yields. In E. coli BL21 (DE3), a fusion gene combining lactoferricin and a modified magainin spacer was multimerized and expressed under IPTG induction. The tetrameric form maximized expression, yielding 60 mg/L of purified recombinant lactoferricin after enzymatic cleavage (Kim et al. 2006). In P. pastoris, human lactoferrin expression using the pPIC9K vector and a methanol/glycerol (4:1) feeding strategy achieved 1200 mg/L in high-cell-density fermentation (Cui et al. 2022; Jiang et al. 2008). Porcine lactoferrin (rpLF) expression in P. pastoris with the glucose-inducible G1 promoter reached 2800 mg/L in a 5 L fermenter (Table 1). The rpLF exhibited iron-binding capacity and inhibited E. coli, Staphylococcus aureus, Candida albicans, and cancer cell lines <!-- page 11 continues this paragraph | read_via: text-layer --> (A549, MDA-MB-231, Hep3B), with its hydrolyzed form showing enhanced antimicrobial and anticancer activity (Yen et al. 2024).

<!-- page 11 | read_via: text-layer -->

Bovine lactoferrin (bLF), derived from cow’s milk or produced recombinantly, has been granted GRAS status by the FDA for specific food applications. The FDA issued GRAS Notice GRN 77 in 2001 for bLF isolated from bovine milk (GRAS Notice (GRN) No. 77), approving its use in sports and functional beverages at levels up to 100 mg per serving. In 2025, GRN 1219 expanded approval for recombinant bLF produced in P. pastoris for use in chewing gum, dietary supplements, and functional foods (Superti 2020; GRAS Notice (GRN) No. 1219). Lactoferrin’s antimicrobial, nutritional, and functional properties make it a versatile ingredient in the food industry, enhancing safety, nutritional value, and health benefits in products like infant formulas, meat, and functional beverages (Figure 2; González-Chávez et al. 2009).

##### 2.4.2 Lysozyme

Lysozyme is a safe antimicrobial enzyme that hydrolyzes β-1,4-glycosidic linkages in bacterial peptidoglycan, leading to cell lysis (Callewaert and Michiels 2010). Human lysozyme (HLY) exhibits a threefold higher bactericidal activity and thermal stability than egg-derived lysozyme (Wilken and Nikolov 2011), and microbial PF, especially in P. pastoris, offers a scalable route for food preservation applications. In P. pastoris KM71H, copy-number amplification and activation of the unfolded protein response via Hac1p coexpression increased HLY secretion from 437 mg/L and 61,900 U/mL to 520 mg/L and 78,600 U/mL (Liu et al. 2020). Similarly, an optimized six-copy construct (opt-hLYZ-6C) reached 220 mg/L and 14,680 U/mL in shake-flask culture, and coexpression of Pdi1 and Ero1 further enhanced production to 340 mg/L and 21,200 U/mL. High-density fermentation of the engineered strain in a 5-L bioreactor yielded 2340 mg/L and 1.76 × 105 U/mL, representing ∼ 2.3-fold improvements compared to the single-copy strain (Table 1; He et al. 2020).

Lysozyme has been declared as GRAS by the US FDA (GRAS Notice (GRN) No. 853) for use as an enzyme in the production of ingredients produced by microbial PF such as xanthan gum, gellan gum, and yeast extracts to assist in the removal of cellular debris. Due to the allergenic potential of lysozyme, the FDA has concluded that “egg white lysozyme” labeling is mandatory for bulk and packaged foods containing lysozyme (Khorshidian et al. 2022). Lysozyme, synthesized microbially in P. pastoris and other microorganisms, serves as a potent natural antimicrobial agent in the food industry, enhancing preservation, safety, and functionality in dairy, meat, seafood, and functional foods (Figure 2).

The nutritional and functional proteins, including lactoferrin and lysozyme, have been predominantly produced in P. pastoris, which offers high-yield secretory expression, eukaryotic PTMs, and established regulatory pathways. P. pastoris achieved titers of 1200 mg/L for human lactoferrin, 2800 mg/L for porcine lactoferrin, and 2340 mg/L for HLY (Cui et al. 2022; Yen et al. 2024; He et al. 2020), demonstrating superior scalability. E. coli has been used for lactoferricin production (60 mg/L) but lacks eukaryotic PTMs and yields lower titers (Kim et al. 2006). Regulatory acceptance is well-established: bLF and lysozyme have received FDA GRAS status, confirming the commercial viability of P. pastoris -derived nutritional proteins.

#### 2.5 Processing and Enabling Proteins

Processing and enabling proteins encompass a diverse group of enzymes and functional proteins that facilitate food industrial bioprocessing. This section examines recent advances of critical proteins including proteases, lipases, and amylases, highlighting their production optimization and industrial applications in food.

##### 2.5.1 Proteases

Proteases represent one of the most widely used enzymes, with applications spanning food processing, detergents, and biotechnology. For instance, bovine chymosin, a key protease in cheese production, has been successfully expressed in P. pastoris using constitutive glycolytic promoters (PTEF, PGAP, PPGK) as methanol-free alternatives to the traditional PAOX1 system. The PTEF-driven system achieved superior production compared to PAOX1, with secreted chymosin demonstrating equivalent substrate specificity and thermostability to commercial preparations after single-step molecular exclusion chromatography purification (Barros et al. 2025). Similar optimization strategies have been applied to bacterial protease production in E. coli, where signal peptide engineering increased extracellular protease activity from 61.6 ± 9.6 U/mL to 5200 ± 230 U/mL, raising the extracellular activity percentage from 10% to 91.5% (Zhu et al. 2016). In P. pastoris, the yield of the proteases reached 12,870 mg/L, and the enzyme activity was approximately 49,370 U/mL, indicating a indusial high-level production was achieved in P. pastoris (Table 1; Ma et al. 2016). Notably, in the United States, several PF-derived proteases have obtained regulatory approval for food use, as evidenced by their GRAS notifications (e.g., GRAS Notice (GRN) No. 1061).

##### 2.5.2 Amylases

Amylases rank as the second most widely produced enzymes globally, with thermostable variants being particularly valuable for industrial applications. The hyperthermophilic α-amylase from Pyrococcus furiosus was successfully produced in B. subtilis through a multifaceted optimization strategy. Coexpression of the native chaperone peptidyl–prolyl cis–trans isomerase via Clustered Regularly Interspaced Short Palindromic Repeats-associated protein 9 (CRISPR/Cas9) genomic integration, combined with culture heat treatment (90◦C for 15 min) and fermentation optimization, yielded a soluble activity of 3806.7 U/mL (Zhang, Tan, et al. 2021). Parallel efforts in P. pastoris focused on a deep-sea-derived acid-resistant α-amylase, where screening of efficient signal peptides, multicopy integration, and engineering of 31 chaperones and 11 vesicle transport factors collectively increased production 3.4-fold, achieving 25,000 U/mL in 3-L bioreactor cultivation (Table 1; Zhang et al. 2025). The regulatory pathway for these enzymes is well-established, with multiple GRAS notifications granted by the FDA, such as GRAS Notice (GRN) No. 1097 and GRAS Notice (GRN) No. 1011, confirming their safety for use in food processes.

<!-- page 12 | read_via: text-layer -->

##### 2.5.3 Lipases

Lipases are key industrial biocatalysts widely used in food processing, particularly for lipid modification processes such as interesterification, transesterification, and structured lipid production. Remarkable progress has been made in their recombinant production in both prokaryotic and eukaryotic systems. Functional expression of the industrially important Candida antarctica lipase B (CalB), an enzyme containing three disulfide bonds, has been successfully accomplished in the cytoplasm of E. coli Origami B strain. Through systematic optimization, expression under the control of a cspA promoter yielded 61 U/mg (Table 1). This efficient CalB expression system, validated in both shake flask and microtiter plate scales, establishes a robust platform for high-throughput screening applications, including directed evolution experiments (Liu et al. 2006). In eukaryotic expression systems, Yarrowia lipolytica lipase (Lip2) has been efficiently produced in P. pastoris through comprehensive strain engineering. Codon optimization via de novo gene design generated syn-lip, which demonstrated significantly enhanced expression compared to the native lip2 gene. Comparative analysis of promoter systems (PAOX1 vs. PFLD1) and expression platforms, including the novel PichiaPink system, identified PAOX1-driven expression as optimal. In bench-scale fermentation, this system achieved exceptional production with wet cell weight of 262 g/L, lipase activity of 38,500 U/mL, and protein content of 2820 mg/L after 96-h methanol induction (Zhou et al. 2015). In addition, filamentous fungal systems such as Aspergillus have long served as important industrial hosts for large-scale lipase production, reaching 550 U/mL (Li et al. 2022; Table 1), owing to their strong protein secretion capacity and well-established fermentation processes. Importantly, several recombinant lipases have received food-use approval under FDA GRAS notifications (e.g., GRAS Notice (GRN) No. 1201 and GRAS Notice (GRN) No. 1196), supporting their commercial deployment.

The processing and enabling proteins have been successfully produced in both prokaryotic and eukaryotic hosts with distinct advantages. P. pastoris achieved exceptionally high titers for proteases (12,870 mg/L) and amylases (25,000 U/mL), benefiting from secretory expression and robust scalability (Ma et al. 2016; Zhang et al. 2025). B. subtilis demonstrated strong potential for amylase production (3806.7 U/mL) through chaperone coexpression and heat treatment (Zhang, Tan, et al. 2021). E. coli enabled efficient lipase expression (61 U/mg) for high-throughput applications (Liu et al. 2006). Regulatory acceptance is well-established, with multiple GRAS notifications (e.g., GRAS Notice (GRN) No. 1061, GRAS Notice (GRN) No. 1097, GRAS Notice (GRN) No. 1201) confirming safety for food use. Certainly, the proven safety and industrial success of food-processing enzymes serve as a strong benchmark for PF-derived APs, which are likewise expected to enable scalable and commercially viable production.

#### 2.6 Special Functional Proteins

Special functional proteins represent an expanding frontier in PF, introducing novel material properties beyond conventional food applications. This category encompasses structural proteins such as silk-based proteins and resilin-like polymers, which enable innovative textures, edible films, and functional biomaterials with tailored physical characteristics.

##### 2.6.1 Silk Proteins

Recombinant spider silk proteins have attracted significant interest due to their exceptional mechanical strength, biocompatibility, and biodegradability. In Bacillus megaterium, secretory production of recombinant spider silk was achieved via the Sec secretion pathway, with signal sequence selection identified as critical for successful extracellular localization. Targeted amino-acid supplementation in minimal media dramatically increased production by 135%, yielding approximately 100 mg/L in flask cultures (Table 1), potentially by alleviating metabolic bottlenecks in ATP and NADPH regeneration. Secretion was further demonstrated to mitigate silk protein toxicity and enhance host performance in glucose-based media (Connor et al. 2024).

E. coli systems have achieved remarkable titers through comprehensive strain and process engineering. A novel E. coli strain specifically engineered for spidroin production achieved titers 4–33 times higher than conventional BL21(DE3), while bioprocess optimization utilizing extended culturing and attenuated induction further increased recombinant silk titers sevenfold (Connor et al. 2023). For the low-molecular-weight spidroin MaSp1s, soluble expression was enabled by SUMO fusion tags and self-shearing intein peptides. RSM optimization in shake-flask fermentation yielded 218.9 mg/L for rMaSp1 and 95.76 mg/L for its dimer rMaSp1s-2Core, with scale-up to 5-L fermenters achieving impressive titers of 1112.2 mg/L and 297.8 mg/L, respectively, through metal ion supplementation and feeding strategy optimization (Table 1; Huang et al. 2025).

Silk proteins have also shown promise in food applications. Sericin, a silk protein typically discarded as waste by the sericulture and textile industries during the degumming process, can be repurposed for food packaging and as a functional food component. When combined with other biomaterials, sericin has proven effective in manufacturing films, coatings, or packaging materials (Seo et al. 2023). Silk fibroin, the most abundant protein in raw silk fiber, can self-assemble into various material structures, including films and coatings for fruits and vegetables. Silk fibroin can effectively slow down water loss and reduce oxidative stress, thereby extending the shelf life of produce. Together, these silk-based materials highlight the potential to valorize waste cocoons and silk by-products for producing safe packaging films and food coatings (Wang, Wu, et al. 2025).

##### 2.6.2 Resilin-Like Proteins

Resilin-like proteins (RLPs) exhibit exceptional elasticity, photocrosslinking capability, and temperature responsiveness, making them valuable for biomedical applications including three-dimensional (3D) hydrogels for cell culture and elastic biomaterials. A streamlined production process utilizing Brevibacillus choshinensis as an expression host has demonstrated superior efficiency for RLP production. This system achieved extracellular secretion of Rec1 resilin regardless of signal peptide <!-- page 13 continues this paragraph | read_via: text-layer --> type, with jar fermenter cultivation under pH control yielding 530 mg/L, surpassing productivities reported in other host systems (Table 1). A simplified, column-free purification protocol employing ammonium sulfate and ethanol precipitation enabled efficient recovery of functional RLPs, which were successfully fabricated into ring-shaped 3D hydrogels while maintaining their elastic properties (Homma et al. 2023). Due to its exceptional elasticity, photocrosslinking capability, and temperature responsiveness, RLPs offer promising applications in food systems. Their elasticity enhances the fibrous texture and chewiness of plant-based meat analogs. Temperature responsiveness allows RLPs to form biodegradable films and coatings with tunable properties for smart packaging that adjusts gas permeability to extend shelf life. Although current RLP applications are primarily biomedical, their unique properties position them as promising materials for advancing plant-based foods, smart packaging, and structured food systems.

<!-- page 13 | read_via: text-layer -->

Special functional proteins have also been produced across diverse hosts with distinct trade-offs. E. coli achieved the highest titers for spider silk (1112 mg/L) through strain engineering and fed-batch optimization (Huang et al. 2025). B. megaterium enabled secretory production (100 mg/L) with reduced toxicity, simplifying downstream processing (Connor et al. 2024). B. choshinensis achieved 530 mg/L for RLPs with efficient extracellular secretion and simplified purification (Homma et al. 2023). Regulatory acceptance for recombinant silk and RLP in food applications remains nascent. Overall, E. coli offers superior titers for structural proteins, while Brevibacillus provides advantages for RLP production with simplified processing.

### 3 Key Technologies and Bottlenecks in Microbial Precision Fermentation of Alternative Proteins

PF-derived APs leverages bacteria, yeast, fungi, and microalgae to produce high-protein biomass through fermentation. This approach achieves shorter production cycles, higher space efficiency, and protein yields, independent of climate or season (Ahmad et al. 2023). Despite these advantages, technical bottlenecks in fermentation feedstock selection, expression host optimization, metabolic engineering, fermentation, and protein purification must be addressed to enable scalable, cost-effective production (Figure 3).

#### 3.1 Selection of Fermentation Feedstock

Feedstock selection is critical in microbial protein synthesis, influencing growth rates, protein yields, production costs, and environmental sustainability. The choice of carbon and nitrogen sources must balance efficiency, accessibility, and safety while aligning with the metabolic capabilities of the host microorganism (Figure 3).

Carbon sources drive microbial proliferation and protein synthesis. Glucose and sucrose, while promoting rapid growth, are costly and compete with food production (Ma et al. 2022; Wang et al. 2019). Low-cost alternatives, such as agricultural residues (e.g., straw, molasses) and industrial by-products (e.g., whey, glycerol), reduce expenses but require pretreatment to remove inhibitors like furfural or phenolic compounds (Kamal et al. 2019; Ma et al. 2020). For instance, A. niger engineered with cellulases achieved protein yields on lignocellulosic biomass comparable to glucose-based media, demonstrating the potential of waste-derived feedstock (Kamal et al. 2019). Gas fermentation, utilizing CO2 or methane, enables carbon-negative production. Ralstonia eutropha combines molasses with CO2 and hydrogen to balance cost and efficiency, while Methylomicrobium alcaliphilum leverages methane for sustainable protein production (Akberdin et al. 2018).

Nitrogen sources significantly affect metabolic pathways and growth dynamics. Inorganic sources, such as ammonium salts and nitrates, are cost-effective but present challenges. Ammonium salts support amino-acid synthesis but may acidify cultures, whereas nitrates require energy-intensive reduction (Kaiser and Huber 2001). Organic sources, like yeast extract and amino acids, enhance growth and metabolite production but degrade slowly, potentially reducing efficiency (Demain and Sanchez 2009). Recently, the upcycling of chitin-containing waste into organonitrogen chemicals has emerged as a promising sustainable alternative. This approach not only provides a renewable organic nitrogen source that can support microbial growth and metabolism but also contributes to waste valorization and circular economy goals (Ma et al. 2020). Ultimately, the choice of nitrogen source must balance cost, metabolic compatibility, fermentation performance, and environmental impact.

Overall, the effective production of the PF-derived AP hinges on judicious feedstock selection-optimizing carbon and nitrogen sources for metabolic compatibility, cost-efficiency, and environmental performance while leveraging waste- and gas-derived substrates, strain engineering, and advanced fermentation strategies to overcome substrate limitations and sustainability challenges.

#### 3.2 Selection of Microbial Precision Fermentation Hosts

The selection of microbial expression hosts is a critical determinant in recombinant protein production, with each system offering distinct advantages and limitations that must be carefully evaluated. Prokaryotic hosts such as E. coli remain popular due to their rapid growth and well-established genetic tools, though their inability to perform eukaryotic PTMs restricts their utility for certain applications (Figure 3). For food-grade production, GRAS-certified B. subtilis presents an attractive alternative with efficient protein secretion and absence of endotoxins (Schumann 2007). Lactococcus lactis also offers particular advantages for functional proteins and vaccine antigens due to its established safety profile (Wells and Mercenier 2003). Eukaryotic expression systems address many of the limitations of prokaryotic hosts, with P. pastoris emerging as a particularly versatile platform capable of supporting glycosylation while maintaining high-density fermentation capacity, making it especially suitable for complex proteins (Choi et al. 2003). While S. cerevisiae benefits from extensive characterization, its nonmammalian glycosylation patterns may limit certain applications (Van de Laar et al. 2007). Other yeast systems including K. lactis, and K. marxianus offer specialized advantages ranging from thermostability to food-grade safety (Manfrão-Netto et al. 2019). For industrial-scale <!-- page 14 continues this paragraph | read_via: text-layer --> production, filamentous fungi like A. niger demonstrate remarkable secretion capacity. Reported activity reaches up to 2500 mg/L for certain glycosylated proteins (Ward et al. 2005). Meanwhile, microalgae represent an emerging sustainable platform leveraging CO2 fixation and photosynthetic efficiency (Chisti 2007). Collectively, these systems demonstrate that no single host is universally optimal; instead, host selection must be strategically matched to protein characteristics, regulatory constraints, and the intended industrial deployment.

<!-- page 14 | read_via: text-layer -->

> **FIGURE 3.** Key technologies and processes for the microbial precision fermentation of alternative proteins. The integrated production pipeline encompasses the selection of sustainable feedstocks and robust microbial hosts, strain optimization through metabolic engineering and gene editing, precision control of fermentation conditions, and the final recovery and purification of protein products. Pictures involved in this part are designed by BioGDP. → `figures/fig-3.md`

Downstream processing considerations significantly influence host selection in recombinant protein production. Bacterial systems, such as E. coli, often accumulate target proteins in the form of inclusion bodies, which necessitate complex and costly denaturation and refolding procedures. In contrast, eukaryotic hosts such as fungi and algae frequently possess the cellular machinery to secrete correctly folded proteins directly into the culture medium. For instance, the secretion of Hb produced by P. pastoris eliminates the need for cell disruption, substantially reduces purification complexity, and consequently lowers the overall cost of industrial-scale manufacturing. This advantage makes secretion-competent hosts particularly attractive for large-scale applications (Shao et al. 2022). Regulatory requirements also dictate appropriate choices, with food applications necessitating <!-- page 15 continues this paragraph | read_via: text-layer --> GRAS-certified strains while industrial processes may prioritize robust organisms capable of utilizing low-cost feedstock. Modern genetic engineering tools, particularly CRISPR-based genome editing, are increasingly enabling precise optimization of host organisms to balance growth characteristics, PTM capabilities, and regulatory compliance for specific protein production applications. Ultimately, host selection must strategically balance productivity, PTM requirements, processing complexity, and regulatory suitability. Prokaryotic hosts offer rapid growth and high titers but lack eukaryotic PTMs and often require costly refolding, while eukaryotic hosts provide PTM capabilities with secretion advantages that simplify purification. GRAS-certified strains (B. subtilis, S. cerevisiae, K. marxianus) are preferred for food applications. No single host is universally optimal and the choice must align with protein complexity, industrial scale, and regulatory constraints to achieve cost-effective production.

<!-- page 15 | read_via: text-layer -->

#### 3.3 Metabolic Engineering and Gene Editing Technology

##### 3.3.1 Metabolic Engineering

Metabolic engineering serves as a foundational discipline within synthetic biology, dedicated to the rational redesign of cellular metabolism for enhanced bioproduction. Recent advances have been achieved across four key engineering strata, including genetic module, enzyme, pathway, and genome, each contributing to the development of efficient microbial cell factories (Figure 3).

Genetic module engineering focuses on tuning the expression dynamics of target genes by designing and optimizing key regulatory elements. The primary objects of study include core genetic parts such as promoters, ribosome binding sites (RBSs), untranslated regions, terminators, and regulatory proteins. A prominent contemporary trend in this field is the application of machine learning (ML)-assisted design to develop and refine these foundational genetic parts, moving beyond traditional trial-and-error approaches. For instance, using an ML-driven promoter design tool, researchers optimized a five-gene tryptophan biosynthesis pathway, increasing production by 106% (Zhang et al. 2020). In another study, a deep learning-based RBS design tool demonstrated high predictive accuracy and generated a novel RBS variant that enhanced gene expression by 35% compared to a conventional strong RBS (Zhang et al. 2022).

At the enzyme level, enhancing catalytic efficiency and stability is critical. For instance, enhancement of heme biosynthesis in K. marxianus was achieved through the screening of more active heme synthases (Tian et al. 2024). Additionally, strategic subcellular localization of these enzymes significantly improved the efficiency of heme production and further promoted Hb synthesis (Xue et al. 2023). ML also plays an increasing role; for example, a structure-guided ML tool engineered an imine reductase, boosting conversion from 10% to 71% and enantioselectivity to 92% ee (Ma et al. 2021).

For pathway-level engineering, computational retrosynthesis tools enable de novo design of biosynthetic routes. Biochemical network integrated computational explorer was used to expand the noscapine pathway and achieved functional reconstitution with high enzyme activity in yeast (Hafner et al. 2021). Similarly, the selection of appropriate biosynthetic routes is pivotal for the production of APs. A case in point is the choice between the C4 and C5 pathways for heme synthesis. This selection critically determines the efficiency of heme production, which in turn directly influences the successful expression and assembly of functional Hb (Tian et al. 2024).

At the genome level, advanced editing tools allow precise and large-scale modifications. Serine recombinase-assisted engineering enabled marker-free multisite integration in nonmodel bacteria, facilitating the screening of 95 heterologous promoters (Elmore et al. 2023). In another example, CRISPR-based combinatorial knockdown of lsc1 and ssn3 in K. marxianus enhanced Hb production (Tian et al. 2024). The genetic module engineering, pathway-level engineering, and genome-scale engineering are fundamentally enabled by the development of gene editing technologies, particularly CRISPR/Cas systems, which provide the precision, efficiency, and scalability required for targeted genomic alterations, thus serving as the cornerstone of modern metabolic engineering.

##### 3.3.2 Gene Editing Regulation for Alternative Protein Biosynthesis

Microbial genome engineering relies largely on homologous recombination and programmable nuclease platforms, with CRISPR/Cas systems enabling precise genomic modification for improved protein synthesis (Gaj et al. 2013). CRISPR/Cas9, originally derived from bacterial adaptive immunity, enables programmable genome editing through guide-RNA directed Cas9 endonuclease cleavage followed by nonhomologous end joining or homology-directed repair (Meng et al. 2020). Building upon this versatile genome-editing toolbox, recent studies have increasingly focused on its application in regulating and optimizing the biosynthesis of APs in various microbial hosts. CRISPR/Cas9 enables precise genetic modification in microbial hosts to improve AP biosynthesis, facilitating gene deletion, insertion, and overexpression to enhance feedstock utilization, protein yield, and functional performance in chassis such as P. pastoris, C. glutamicum, and S. cerevisiae. Recent advances in CRISPR/Cas9 genome editing have significantly enhanced Hb production in yeast through targeted genetic modifications. In P. pastoris, KU70 deletion substantially increased homologous recombination efficiency, allowing stable integration of eight heme biosynthesis genes and yielding 3500 mg/L Hb in a 10-L bioreactor (Shao et al. 2022). In C. glutamicum, CRISPR/Cas9 engineering enabled comprehensive pathway optimization, establishing an efficient hemoprotein production platform. Through iterative multimodule optimization of heme biosynthesis, including precursor supply enhancement, metabolic flux redirection, and implementation of the coproporphyrin-dependent pathway, a 90.75-fold heme titer increase was achieved. The engineered HEME3- ΔhrtBA strain produced functional S-Hb (1100 mg/L), clover Hb (1120 mg/L), and porcine Mb (1140 mg/L) in shake flasks, with biochemical properties matching native proteins (Wang, Yin, et al. 2025). Similarly, in S. cerevisiae, CRISPR/Cas9 was employed to disrupt <!-- page 16 continues this paragraph | read_via: text-layer --> genes encoding heme-degrading proteins, thereby reducing heme turnover and further increasing Hb accumulation (Xue et al. 2023). Further optimization in K. marxianus involved systematic knockout of eight genes that inhibit heme or Hb synthesis, with the genes of lsc1 and ssn3 deleted exhibiting the highest production yield (Tian et al. 2024).

<!-- page 16 | read_via: text-layer -->

##### 3.3.3 Regulation of Genetically Modified Microorganisms Edited via CRISPR Technology

The regulatory landscape for GMMs edited via CRISPR technology varies significantly across jurisdictions. Site-directed nucleases, including CRISPR/Cas9, ZFNs, and TALENs, are classified into three types: SDN1 for small insertions or deletions, SDN2 for template-directed small changes, and SDN3 for larger DNA insertions (Ghouri et al. 2023). The United States adopts a product-based framework where SDN1 and SDN2 are generally exempt, while SDN3 triggers strict regulation due to the introduction of foreign DNA (Ghouri et al. 2023). The European Union (EU) follows a restrictive process-based framework, requiring all genome-edited organisms to fall under stringent GMM legislation without exemption (Eckerstorfer et al. 2019). Norway, India, Canada, and Australia have adopted relatively cautious regulatory stances regarding genome-edited microorganisms (Brandt and Barrangou 2019; Kumar 2019; Smyth 2019). Companies favor product-based regulation for reduced costs and faster commercialization, while consumer hesitancy persists due to lack of understanding, with calls for transparent labeling.

While CRISPR/Cas9 and metabolic engineering have advanced AP production, industrial application involves some problems. High-fidelity CRISPR systems reduce off-target effects but often lower editing efficiency, prolonging development. Engineering for maximum titers can impose metabolic burdens, reducing host fitness and fermentation robustness (Tian et al. 2024). Intracellular expression achieves high titers but requires costly cell disruption, while secretion simplifies downstream processing but may limit yield (Shao et al. 2022). A major limitation is the lack of standardized chassis strains, with most engineering remaining protein-specific. Regulatory fragmentation, permissive in the US and Argentina, restrictive in the EU, creates commercialization uncertainty, especially for SDN3-derived products (Ghouri et al. 2023). For industrial AP production, balancing yield, process economics, and regulatory strategy is essential. Success requires scalable bioprocess designs and greater regulatory harmonization to bridge laboratory innovation to commercial reality.

#### 3.4 Optimization of Microbial Precision Fermentation Process and Medium

Microbial PF optimization maximizes productivity and product yield by balancing biochemical and physical parameters. Carbon and nitrogen sources form the metabolic foundation, influencing growth kinetics and biosynthetic pathways, while trace elements (e.g., Mg2 +, Fe2 +, Zn2 +) act as enzyme cofactors regulating key reactions. Environmental factors, including pH (governing enzyme activity and membrane stability), temperature (affecting reaction rates and protein integrity), dissolved oxygen (critical for aerobic metabolism, with insufficient levels limiting energy production and excess causing oxidative stress), and agitation speed (enhancing oxygen transfer but risking shear stress), determine fermentation performance metrics: titer, yield, and productivity (Zani et al. 2019).

The optimization approaches, from RSM to artificial neural network (ANN), navigate this complex parameter space to achieve efficient bioprocesses. RSM, a statistical and mathematical approach introduced by Box and Wilson, optimizes PF by modeling relationships between process variables and metabolite formation parameters using factorial designs and regression analysis (Box and Wilson 1992). RSM efficiently predicts optimal conditions for fermentation and formulation, minimizing experimental runs while maximizing productivity. RSM has been widely applied to optimize fermentation processes and enhance production of food-grade proteins. In Alcaligenes xylosoxydans, RSM optimization of nutrient conditions increased chitinase production 1.4-fold (Vaidya et al. 2003). ANN is another powerful tool for optimizing PF by modeling complex relationships between process variables and metabolite yields. Its ability to handle large datasets and detect hidden patterns makes it suitable for medium design and fermentation control (Singh et al. 2009). Similarly, a hybrid ANN-genetic algorithm approach maximized aspartate-β-semialdehyde dehydrogenase production in E. coli, enhancing native protein concentration and shelf life by optimizing nutrient and process conditions (Khan and Tripathi 2011).

Importantly, medium formulation is itself a major determinant of process performance, and both RSM and ANN approaches have been widely implemented for medium optimization. Medium development nevertheless remains labor-intensive and context-dependent. Shake-flask data are often poorly predictive of fermenter performance due to uncontrolled pH, limited aeration, inadequate mixing, and evaporation effects (Kennedy et al. 1994; O’Kennedy et al. 2003). Moreover, industrial-scale media face variability in composition, cost, availability, and storage logistics, and systematic multiscale validation studies are still limited (Gupta and Rao 2003).

Fermentation optimization for AP production involves key trade-offs. Rich media boost titers but increase batch variability and downstream costs, while defined media offer consistency but may limit productivity (Gupta and Rao 2003). High agitation and aeration enhance oxygen transfer but risk shear stress and oxidative damage. A major limitation is poor scalability: shake-flask data often fail to predict fermenter performance due to uncontrolled pH and oxygen transfer, requiring costly multiscale validation (Kennedy et al. 1994). Optimization tools like RSM and ANN are labor-intensive and context-dependent. For industrial AP production, integrated strategies balancing titer, yield, and process economics are essential. Early transition to pilot-scale fermentation and standardized media formulations can reduce scalability risks and accelerate commercialization.

#### 3.5 Separation and Purification of Proteins

Protein separation and purification, as a critical downstream bioprocessing technology, require well-defined strategies and continuous optimization to establish efficient protocols. Protein separation primarily focuses on removing insoluble materials, <!-- page 17 continues this paragraph | read_via: text-layer --> host cell components, and bulk impurities, whereas protein purification aims to further enrich the target protein to the desired purity, concentration, and biological activity. The overall goal is to achieve these targets with minimal processing steps, which is essential for subsequent applications in food systems (Łojewska et al. 2016). The complete purification workflow typically comprises three stages: pretreatment (cell disruption, solid–liquid separation), crude isolation (precipitation, dialysis, ultrafiltration), and fine purification via chromatography (ion exchange, affinity, size exclusion, hydrophobic interaction; Arora 2013). Electrophoretic techniques (e.g., SDS-PAGE) assess purity, while ultrafiltration or dialysis could concentrate and desalt proteins (Ghosh 2002). Purity and activity could also be further verified using HPLC, mass spectrometry, or enzymatic assays (Figure 3; Lu et al. 2022).

<!-- page 17 | read_via: text-layer -->

Sample pretreatment prior to protein purification aims to release total proteins while maintaining target protein activity, and also serves as the initial separation step to liberate proteins from complex biological matrices. Depending on material characteristics, mechanical methods (e.g., ultrasonication, high-pressure homogenization) or nonmechanical methods (enzymatic digestion, freeze–thaw cycling) can be employed. Due to their mild and efficient conditions, enzymatic methods are widely applied— for instance, Viscozyme treatment improves soybean protein recovery from 42% to 83% (Penha et al. 2020), and ultrasonication is commonly employed to disrupt E. coli or P. pastoris cells for protein release (Lu et al. 2022). These pretreatment methods can also serve as auxiliary approaches in subsequent purification steps.

In the process of crude isolation, post–pretreatment protein extracts typically contain various impurities including cell debris, aggregates, nucleic acids, lipids, and polysaccharides (Royce et al. 2018), necessitating selective separation methods that preserve target protein integrity. Precipitation techniques such as salting-out, isoelectric precipitation, and organic solvent fractionation exploit solubility differences for rapid bulk extraction (Matulis 2016). Ultrafiltration, a membrane-based process widely applied in protein concentration and desalination, utilizes cellulose acetate membranes valued for their stability, hydrophilicity, and cost-effectiveness (Thammasena et al. 2020). Dialysis effectively separates proteins from small molecules via semipermeable membranes, with optimization depending on buffer exchange time, system design, and membrane properties, proving particularly useful for desalting high-salt protein solutions (Echave et al. 2021). A practical application was demonstrated by Khazi et al. in phycocyanin purification, where ammonium sulfate precipitation combined with overnight dialysis successfully isolated this valuable antioxidant and anticancer protein from cyanobacteria (Khazi et al. 2018). Tangential flow filtration (TFF) is a standard industry technique for protein separation from cellular debris. A recent study compared three TFF modalities, including hollow fiber (HF), flat-sheet cassette, and vibro membrane filtration (VMF), for E. coli recombinant protein clarification. The results showed that VMF achieved uniformly higher target protein recovery than HF at equivalent loading, while HF and VMF performed comparably in cell density and lysate protein load. Both VMF and HF were identified as easily optimized and operated TFF modalities for efficient clarification of recombinant proteins from complex crude bacterial matrices (Reid et al. 2025).

Fine purification employs chromatographic techniques that exploit differences in molecular properties and represents the core step of protein purification. Gel filtration chromatography separates proteins by size using porous matrices like dextran or agarose, though it requires longer columns and slower flow rates (London et al. 2014). Ion exchange chromatography utilizes charged resins to separate proteins based on electrostatic interactions, offering high resolution and scalability (Jungbauer and Hahn 2009). Affinity chromatography provides exceptional specificity through biological interactions between target proteins and immobilized ligands, with His-tags being widely used for recombinant protein purification (Block et al. 2009). Hydrophobic interaction chromatography separates proteins based on surface hydrophobicity, regulated by salt concentrations (Queiroz et al. 2001). These methods are often combined for optimal purification, for instance, gel filtration with affinity chromatography was used to obtain high-purity N-methyl-D-aspartate receptors for structural studies (Zhang, Ye, et al. 2021), while ion exchange chromatography effectively removes host cell impurities during therapeutic protein production. Recent advances include engineered protein A ligands for antibody purification and novel adsorbents like CTS-p(HEMA)-Cu2 + for contaminant detection (Chen et al. 2021). The choice of technique depends on the target protein’s characteristics and intended application, with chromatography remaining indispensable for obtaining research-grade and therapeutic proteins (Du et al. 2022).

Downstream processing is a major cost driver in AP production. Key trade-offs include purity versus yield: chromatography achieves high purity but sacrifices yield and requires costly resins, while membrane-based techniques like TFF offer higher throughput with moderate purity (Reid et al. 2025). Intracellular versus extracellular expression: intracellular production yields higher titers but requires energy-intensive cell disruption; secretion simplifies processing but may limit yield (Shao et al. 2022). A key limitation is the lack of platform purification strategies. Each protein–host combination requires bespoke development due to variations in physicochemical properties, increasing costs, and timelines. For industrial AP production, balancing purity, yield, and cost is essential. Integrating upstream strain engineering to reduce the formation of by-products, adopting membrane-based technologies for initial clarification, and reserving chromatography for final polishing can reduce downstream complexity and achieve cost-competitive biomanufacturing.

#### 3.6 Interdependence of Key Factors in Precision Fermentation-Derived Alternative Protein Production

The successful production of APs through PF depends on the close coordination of multiple process dimensions, including feedstock selection, host choice, metabolic engineering, fermentation control, and downstream separation/purification. These elements do not act independently; rather, each one shapes the performance and constraints of the others across the entire production chain. Feedstock composition influences cellular metabolism, growth behavior, protein yield, and the formation of by-products that may complicate purification. Host choice defines the biological basis of production, affecting productivity, PTM capacity, secretion characteristics, and regulatory <!-- page 18 continues this paragraph | read_via: text-layer --> compatibility, while also setting the boundary conditions for subsequent engineering strategies. Metabolic engineering can further improve strain performance by redirecting fluxes toward target protein synthesis and limiting unwanted metabolites, although such interventions must be balanced against cellular fitness and process stability. Fermentation conditions then determine how effectively these upstream design choices are translated into actual production performance, as factors such as pH, temperature, and oxygen availability strongly influence yield, product quality, and impurity formation. Finally, downstream processing governs product purity and economic feasibility, with its complexity largely determined by expression mode and the impurity burden generated upstream. Taken together, these factors constitute a tightly connected production system in which decisions made at one stage often influence outcomes at several others. For this reason, the development of PF-derived APs for food applications requires an integrated, systems-level perspective rather than isolated optimization of individual steps.

<!-- page 18 | read_via: text-layer -->

### 4 Challenges in the Application of Precision Fermentation-Derived Alternative Proteins in Food Industry

#### 4.1 Technological Challenges

PF-derived APs used in the real food matrix face significant challenges in replicating the sensory characteristics of animal proteins, primarily due to inherent differences in molecular structure and physicochemical properties. While microbial proteins produced through fermentation exhibit functional properties that vary considerably across microbial species and cultivation systems, they frequently develop musty off-flavors that compromise their acceptability (Gamarra-Castillo et al. 2022). These off-flavors present a major hurdle, as current mitigation strategies predominantly rely on flavor additives, though the stability and compatibility of natural flavorings require further optimization.

In addition, flavor replication also remains particularly challenging for PF-derived APs. For instance, plant proteins often carry beany and grassy flavors (Sha and Xiong 2020), while microbial proteins frequently develop distinct musty off-flavors that require masking or removal (Gamarra-Castillo et al. 2022). Future advancements demand innovations in both strain development and bioprocessing to produce neutral-tasting protein isolates, coupled with intensified research on flavor modulation during fermentation. Emerging approaches include genetic engineering of microbial hosts to reduce off-flavor compound production by deleting the related coding genes in biosynthetic pathways and optimization of downstream processing to remove undesirable flavor molecules while preserving protein functionality.

Moreover, the functionality of PF-derived APs is heavily influenced by strain selection and bioprocessing conditions. Unlike plant-based proteins that demonstrate predictable gelation and emulsification capabilities (albeit requiring higher concentrations and temperatures), microbial-based protein functionality shows substantial variation depending on the production organism, whether yeast, fungi, or bacteria, and the specific fermentation parameters employed (Mishyna et al. 2021). This variability necessitates sophisticated process control to ensure consistent protein quality and performance (Figure 4).

#### 4.2 Nutritional Challenges

PF-derived APs are increasingly positioned as components of sustainable diets, yet their nutritional characteristics present both advantages and limitations. Microbial proteins from yeast, fungi, or bacteria typically exhibit more complete essential amino-acid profiles than many plant proteins, although overall quality depends strongly on strain selection, feedstock, and downstream processing (Coelho et al. 2020). Selected microbial species can meet or exceed FAO/WHO amino-acid requirements (Gorissen et al. 2018). Micronutrients, however, remain a key limitation. Like other AP categories, PF products generally lack vitamin B12 and heme iron, nutrients typically provided by animal foods (Smith et al. 2022). Although PF enables intrinsic fortification through metabolic engineering or cultivation strategies, the efficacy and bioavailability of such enhancements require further evaluation (Post and Hocquette 2017).

The classification of some PF-derived APs as ultraprocessed foods raises questions about long-term health impacts, particularly regarding cardiovascular risks (Monteiro et al. 2019). Current evidence suggests these products typically offer favorable macronutrient profiles with lower saturated fat content compared to animal meats, though sodium levels in formulated products may be substantial. Significant knowledge gaps persist regarding the health effects of long-term consumption, nutrient bioavailability, and the impact of processing methods on protein functionality across different population groups (Monteiro et al. 2019). Future nutritional optimization strategies include complementary blending of PF-derived APs with select plant sources to achieve optimal amino-acid balance, enzymatic treatments to enhance protein digestibility, and advanced fermentation techniques to naturally enrich products with bioavailable micronutrients using specialized microbial strains or enrichment materials (Figure 4). The development of tailored fermentation processes represents a promising pathway to address current nutritional limitations while maximizing the health potential of microbial proteins.

#### 4.3 Safety and Toxicity Issues

The safety profile of PF-derived APs presents unique concerns that differ significantly from those of plant-based or insect protein sources. Unlike traditional protein sources with established consumption histories, these novel microbial proteins introduce distinct hazard categories that require comprehensive assessment. Raw materials used as microbial culture substrates may introduce heavy metals (Pb, As, Hg, Cd), pesticide residues, and mycotoxins, which can be concentrated during the fermentation process (Banach et al. 2020; Meyer et al. 2021). More specifically, PF-derived proteins present additional risks from toxic metabolites and process-related contaminants that are inherently linked to the fermentation organism and conditions (Ritala et al. 2017). In addition to these chemical and metabolic hazards, raw materials and processing steps can also serve as entry points for foodborne pathogens, posing significant microbial safety risks in <!-- page 19 continues this paragraph | read_via: text-layer --> AP products. For instance, a comparative study on the growth of Listeria monocytogenes, Salmonella enterica, B. subtilis, and Paenibacillus in ultrahigh temperature processed bovine milk versus plant-based beverages (coconut, almond, cashew) found that these pathogens proliferated at higher rates in plant-based beverages at 8◦C and 20◦C compared to bovine milk, indicating potential risks for listeriosis and salmonellosis if products are stored improperly after opening (Bartula et al. 2023).

<!-- page 19 | read_via: text-layer -->

> **FIGURE 4.** Challenges and prospective solutions in the microbial precision fermentation of alternative proteins. This illustration delineates the primary challenges, including technological, nutritional, safety–toxicity, and ethical domains, confronting the field, with dotted-line arrows linking each key obstacle to its corresponding promising strategies. → `figures/fig-4.md`

In plant-based meat alternatives, complex formulations and processing steps create additional contamination vulnerabilities, as these products are nutrient-rich and highly susceptible to bacterial contamination during storage (Caldwell and Mills 2023). A study investigating the preservative effects of chitosan, tea polyphenols, and nisin on plant-based meats demonstrated that untreated control samples exceeded microbial limits within 14 days of storage, with sensory scores declining from 90 to 52, accompanied by tissue degradation and off-flavors. In contrast, samples treated with a combination of 1% chitosan, 2.5% tea polyphenols, and 0.04% nisin extended shelf life to 56 days (Dai et al. 2022). These findings suggest that postprocessing contamination remains a critical concern, and biological preservatives may offer an effective nontoxic mitigation strategy. Yet, the effects of downstream processing on these contaminants, including their potential transformation or concentration, remain poorly understood, representing a critical knowledge gap (Banach et al. 2020).

Allergenicity represents another predominant safety challenge for PF-derived APs. Microbial PF hosts, including genetically modified strains, may introduce novel allergenic compounds or alter immunoreactivity through modified protein structures (Samarasiri et al. 2023). This is further complicated by the utilization of known allergenic substrates (e.g., soy, wheat) in some fermentation processes, creating potential for carryover allergens. The current understanding of how fermentation affects protein immunogenicity remains incomplete, and existing allergen databases are inadequate for comprehensive safety assessments of these novel proteins (Fernandez et al. 2021). Notably, concentrated protein isolates (70%–95% purity) typical of fermentation-derived products may increase exposure to potential allergens, raising questions about dose–response relationships (Hertzler et al. 2020).

Ensuring the safety of PF-derived APs demands integrated approaches across the production chain. This includes rigorous contaminant screening of both input substrates and final products, with particular attention to microbial toxins and process-induced compounds. Processing innovations should combine targeted reduction of antinutrients with nonthermal microbial inactivation methods where appropriate. Additionally, comprehensive allergenicity assessment protocols must be developed specifically for PF-derived APs, including evaluation of novel epitopes and dose–response relationships (Figure 4). The establishment of strain-specific safety profiles and processing parameter controls will be essential for building consumer confidence in these novel protein sources.

#### 4.4 Biosafety, Risk Assessment, and Societal Acceptance

The deployment of GMMs in closed-system fermentation for AP production necessitates comprehensive ethical governance and <!-- page 20 continues this paragraph | read_via: text-layer --> sophisticated safety assessment protocols. While this technology offers sustainable protein solutions, it introduces multifaceted risks spanning environmental, health, and technical dimensions that demand integrated mitigation strategies.

<!-- page 20 | read_via: text-layer -->

A primary environmental concern involves the potential for horizontal gene transfer, where exogenous genes, particularly those conferring antibiotic resistance, may disseminate to natural microbial populations (Nielsen et al. 2014). Such genetic exchange could fundamentally alter microbial community structure and functionality, potentially enhancing resistance profiles in environmental microorganisms and threatening ecosystem integrity. In agricultural contexts, unintended release of GMMs may disrupt soil microbiomes, compromising soil health and plant productivity (Philippot et al. 2013). These risks indicate the necessity of robust containment strategies, including physical barriers in fermentation systems and biological containment through auxotrophic strains that cannot survive outside controlled conditions.

GMM safety evaluation employs integrated methodological frameworks combining sophisticated genomic analyses with computational modeling. Whole-genome sequencing serves as the cornerstone for risk assessment, with strategy varying by microbial complexity. For prokaryotic hosts, high-coverage short-read sequencing typically suffices to verify insert structure and exclude major off-target events. However, complex fungal hosts often require telomere-to-telomere assemblies using long-read platforms to resolve repetitive regions and structural variations (Wick et al. 2021). Subsequent analytical pipelines utilize hybrid assemblers and specialized variant callers to achieve comprehensive genome characterization. With sequenced genome information, bioinformatic screening employs curated databases such as CARD (Alcock et al. 2020) and AMRFinderPlus (Feldgarden et al. 2021) to identify antimicrobial resistance and virulence factors. Meanwhile, tools like MOB-suite and geNomad assess horizontal gene transfer potential by detecting mobile genetic elements (Camargo et al. 2024). Metabolic risk evaluation is supported by biosynthetic gene cluster prediction via antiSMASH (Blin et al. 2023), and ecological implications are modeled through genome-scale metabolic reconstructions facilitated by COBRA/memote (Heirendt et al. 2019). For environmental monitoring, event-specific colony PCR, dPCR, and qPCR (Huggett 2020) offer high-sensitivity detection, complemented by metagenomic surveillance.

Beyond technical safety considerations, societal acceptance and consumer attitudes play a critical role in the successful adoption of PF-derived APs. Consumer perceptions of these products are mixed, with initial responses ranging from curiosity to skepticism. Key advantages recognized by consumers include environmental benefits and animal welfare, though many express a desire to taste and test products themselves to assess equivalence with conventional counterparts. Debates over naturalness and regulatory complexity persist, yet respondents often distinguish PF-derived products from traditional products. Functional benefits, such as enhanced nutritional bioavailability, may further drive acceptance, as consumers have shown preference for superior proteins over nutritionally equivalent alternatives. Notably, protein additives are already widely perceived as benign functional ingredients in existing foods, providing a favorable precedent for PF-derived functional proteins (Mankad and Carter 2025). These societal factors highlight the importance of transparency, consumer engagement, and effective communication alongside rigorous safety assessment to facilitate broader acceptance of PF-derived APs.

#### 4.5 Regulatory Framework for Precision Fermentation-Derived Alternative Proteins

##### 4.5.1 Global Principles

Across major global jurisdictions, PF-derived APs are predominantly regulated under existing “novel food” or analogous premarket authorization frameworks. These products undergo rigorous, risk-based, and product-specific safety assessments that comprehensively evaluate multiple aspects, including the identity and composition of the product, the details of the manufacturing process and quality controls, potential toxicological and allergenic risks, estimated dietary exposure, and appropriate labeling and claims to ensure consumer safety and transparency (FAO and WHO 2024; EFSA 2023). Notably, regulatory pathways can vary based on product characteristics. For instance, microbially produced ingredients that are chemically identical to established food constituents may qualify for streamlined approval routes, such as the GRAS process in the United States or analogous procedures in other countries (USDA 2019; UK FSA 2025; FAO and WHO 2024; FDA 2023).

This global regulatory development occurs against the backdrop of increasing research and commercialization activities in PF-derived AP products. International organizations such as the FAO and the WHO are facilitating coordination among national regulators. They have established an informal Technical Working Group to enable sharing of regulatory approaches and risk management measures. As of September 2024, this initiative has engaged over 110 individuals from 35 Codex Alimentarius Commission members, reflecting a concerted effort to harmonize expectations and advance collective understanding in this emerging field (FAO and WHO 2024). Developments in countries with established novel food frameworks for PF-derived AP products are summarized in Table 2.

##### 4.5.2 Countries With Established Novel Food Frameworks

4.5.2.1 European Union. Within the EU, PF-derived AP products fall under the Novel Food Regulation (EC 2015/2283), which requires a centralized, science-based premarket authorization. Applicants must submit a comprehensive scientific dossier to the European Food Safety Authority (EFSA) describing the production microorganism and genetic construct, fermentation process, final product specifications, toxicological, and allergenicity data, nutritional evaluation, and dietary exposure estimates. EFSA’s Panel on Nutrition, Novel Foods and Food Allergens conducts a structured safety assessment based on hazard identification, hazard characterization and exposure assessment. Following a favorable EFSA opinion, the European Commission (EC), in consultation with Member States, authorizes the product with specified conditions of use, labeling requirements and, <!-- page 21 continues this paragraph | read_via: text-layer --> where relevant, postmarket monitoring obligations (EFSA 2023, 2024, 2025a). Across the production chain, EU food-law principles, including traceability, operator responsibility, food-hygiene regulations, good manufacturing practice, and hazard analysis, and critical control points, must be consistently applied to ensure safety and process integrity. EFSA further supports this process through updated guidance documents and expert meetings that refine approaches to hazard identification, exposure assessment, and emerging safety challenges (EFSA 2023, 2024, 2025a; FDA 2025; FAO and WHO 2024).

<!-- page 21 | read_via: text-layer -->

> **TABLE 2.** Regulatory approvals and labeling frameworks for precision fermentation-derived alternative proteins in representative countries. → `tables/table-2.md`

Recently, EFSA issued the updated “Guidance on the characterization of microorganisms in support of the risk assessment of products used in the food chain” (EFSA 2025b), which further clarifies key technical requirements for the safety evaluation of PF-derived products in the food chain. The updated guidance notably expands the scope of assessment to include all food chain products related to microorganisms, imposes stricter microbial characterization requirements with whole-genome sequencing established as the standard method and more detailed scrutiny of safety-related genes, specifies clear mandates for testing viable microorganisms and residual DNA in final products, extends environmental risk assessment to all microbial categories with nine refined risk areas, strengthens the decision-making mechanism under the qualified presumption of safety framework for clearer safety conclusions, and entails substantial implications for applicants by requiring comprehensive updates to dossier preparation. Collectively, these updates establish a more systematic and rigorous technical framework for the safety assessment of PF-derived AP products (EFSA 2025b).

The practical implementation of this regulatory framework is evidenced by several recent case examples. For instance, S-Hb obtained a favorable safety opinion from EFSA in 2024, though it still awaits final authorization by the Commission (EFSA Panel et al. 2024). Thaumatin (E957), a sweet protein derived from fermentation, has already been approved for use, however, other PF-sourced sweet proteins such as brazzein and monellin currently lack authorization (Younes et al. 2021). In 2022, Perfect Day submitted a novel food application for its animal-free whey protein produced via PF, which remains under EFSA evaluation (Figure 5; New Protein Network 2022). Regarding labeling, there is currently no standard EU-wide regulation specifically for PF-derived AP products. This gap is presently addressed by national legislation of Member States, within the overarching requirement that all labeling must be clear and not misleading to consumers (FAO and WHO 2024).

4.5.2.2 United States. In the United States, the PF-derived AP products are regulated under a joint framework managed by the FDA and United States Department of Agriculture Food Safety and Inspection Service (USDA-FSIS). Jurisdictional boundaries are determined by the biological source of the cultured cells. Under a formal interagency agreement established in 2019, the FDA maintains exclusive oversight over all nonlivestock species, including seafood, with the exception of catfish, as well <!-- page 22 continues this paragraph | read_via: text-layer --> as all cell-based pet foods. For livestock and poultry, the FDA regulates cell collection, bank establishment, and all stages of cell growth through to harvest. Subsequent processing, packaging, and labeling activities fall under the authority of USDA-FSIS (USDA 2019; FDA 2025).

<!-- page 22 | read_via: text-layer -->

> **FIGURE 5.** Global regulatory approval status of precision fermentation-derived alternative proteins. This figure illustrates the current approval status across key jurisdictions, including the European Union, United States, Singapore, Canada, Australia, New Zealand, and India, where specific products derived from microbial synthesis have received regulatory authorization. Pictures involved in this part are designed by BioGDP. → `figures/fig-5.md`

The regulatory landscape for PF-derived AP products is more advanced. S-Hb is approved as a color additive in meat analogues (GRAS Notice (GRN) No. 737). Oobli received GRAS “No Questions” letters for brazzein and monellin, marking the first approval of PF sweet proteins (Oobli 2023). TurtleTree’s PF-derived lactoferrin achieved self-affirmed GRAS status in 2023 (Green Queen 2023). Perfect Day, Remilk, and Imagindairy each have GRAS status for PF whey protein (Perfect Day 2022; Remilk 2022; FoodNavigator-USA 2024), while New Culture has approval for PF casein (New Culture 2023). Additionally, lysozyme has also been declared as GRAS by the US FDA (GRAS Notice (GRN) No. 853) for use in cheese. In the category of processing enzymes, several PF-derived proteases (e.g., GRAS Notice (GRN) No. 1061) and amylases (e.g., GRAS Notice (GRN) No. 1097, GRAS Notice (GRN) No. 1011) have obtained GRAS notifications, as have recombinant lipases (e.g., GRAS Notice (GRN) No. 1201, GRAS Notice (GRN) No. 1196). Furthermore, recombinant collagen produced by E. coli has successfully attained regulatory approvals for specific applications (GRAS Notice (GRN) No. 1171; Figure 5).

4.5.2.3 China. In China, the PF-derived APs are regulated as “New Food Raw Materials” under the administrative framework established by the National Health Commission (NHC) in accordance with the Measures for the Safety Review of New Food Raw Materials. This regulatory pathway requires a mandatory premarket safety assessment and approval by the NHC before any such products can be legally marketed. Applicants must submit a comprehensive application dossier, which includes detailed information regarding product identity, manufacturing process, intended use levels, and full safety assessment data (CFSA 2024). The technical evaluation is conducted by the China National Center for Food Safety Risk Assessment (CFSA). Upon approval, the authorized ingredients are publicly announced and incorporated into the official list of approved new food raw materials (NHC 2013, 2025; CIRS/CFSN 2025). However, no PF-derived AP products, including sweet proteins and dairy protein replacements, have received regulatory authorization in China.

4.5.2.4 Other Countries With Established Novel Food Frameworks. Several jurisdictions have established dedicated or adapted pathways for PF-derived APs. The United Kingdom largely follows the assimilated European Union Novel Food Regulation (EC 2015/2283), administered domestically by the Food Standards Agency, while England is advancing precision-breeding rules that may influence future labeling (UK FSA 2025; UK Legislation 2015). Singapore regulates these products under its Novel Food Framework through mandatory premarket safety assessment and detailed technical guidance, including checklists tailored for precision and biomass fermentation. Singapore was the first to authorize commercial sales of a cultivated meat product in 2020 and has permitted S-Hb at up to 0.45% in <!-- page 23 continues this paragraph | read_via: text-layer --> plant-based analogues, although other PF-derived products such as lactoferrin and sweet proteins have not yet received public authorization (Singapore Food Agency 2025a, 2025b; BBC News 2023; EFSA Panel et al. 2024).

<!-- page 23 | read_via: text-layer -->

Canada classifies PF-derived APs as novel foods requiring notification, and has approved S-Hb at up to 0.8% in meat analogues (Health Canada 2020). Australia and New Zealand treat such ingredients as nontraditional foods under Food Standards Australia New Zealand and concluded that S-Hb at similar levels poses no public health concerns (FSANZ 2022). South Korea has explicitly amended its regulations to include PF-derived ingredients, although English-language documentation remains limited (Keller and Heckman 2024).

Japan, Indonesia, Thailand, India, Brazil, Argentina, and Chile generally apply existing novel food, biosafety or general food rules, with frameworks at different stages of development. Brazil’s Resolution RDC 839/2023 now explicitly covers PF- and cell-culture-derived products (ANVISA 2023); Thailand applies Novel Food Notification No. 377 (Thailand FDA 2016, 2025); and India has granted premarket approvals for PF-derived proteins such as nonanimal whey (GFI India 2023). Collectively, these developments build regulatory momentum and possibly complement established pathways in the United States, China, and the EU.

##### 4.5.3 Challenges and Recommendations for Global Regulatory Harmonization

Despite the growing global interest in microbial PF of APs, the regulatory landscape remains highly fragmented across jurisdictions. Mature markets such as the EU, United States, and Singapore have established relatively structured approval pathways; however, these processes vary significantly in their scope, stringency, and timelines. In emerging economies, PF-derived APs are increasingly being considered within broader novel food frameworks, yet the absence of dedicated regulations often creates uncertainty for market entrants.

Key challenges contributing to this fragmentation include divergent safety assessment requirements, inconsistent labeling standards, and, in some cases, outright product prohibitions based on differing interpretations of genetic modification. These inconsistencies not only complicate international trade but also increase the compliance burden for manufacturers seeking to commercialize PF-derived APs across multiple markets. To address these challenges, greater international coordination is urgently needed. Multilateral efforts led by the Food and Agriculture Organization (FAO) and the World Health Organization (WHO) are already underway to develop harmonized guidelines and facilitate information sharing among regulatory bodies. Going forward, we recommend that policymakers pursue mutual recognition agreements, align safety assessment frameworks, and establish transparent communication channels to reduce regulatory divergence. Such harmonization efforts will be essential to support the safe and sustainable global growth of PF-derived APs while maintaining public trust and ensuring consumer safety.

### 5 Conclusion and Outlook

PF-derived APs have progressed from proof-of-concept demonstrations toward early industrial deployment; however, its translation into real food systems remains fundamentally constrained by biological and process-level complexity rather than by protein yield alone. While microbial platforms are highly effective in producing individual nutritional, functional, or sensory proteins, current approaches largely operate in isolation and fail to recapitulate the compositional and structural interdependence characteristic of animal-derived foods. In particular, intracellular resource allocation, protein folding and secretion capacity, and product heterogeneity impose practical limits on multiprotein coproduction, which are often underappreciated in laboratory-scale studies.

Future advances in PF-derived APs will therefore require a shift from single-target optimization toward integrated system design. This includes engineering microbial chassis capable of coordinated expression and balanced secretion of multiple protein classes, coupling strain development with food-relevant bioprocess control strategies, and aligning upstream design with downstream purification and formulation requirements. Importantly, safety evaluation and regulatory considerations should be embedded early in AP strain and process development, rather than treated as post hoc validations, to ensure that emerging products can be realistically translated into compliant food ingredients. Ultimately, the maturation of PF-derived APs will depend not on isolated technological breakthroughs, but on the convergence of synthetic biology, bioprocess engineering, food science, and regulatory science. Establishing this integration will be essential for moving PF-derived APs beyond niche applications toward scalable, safe, and consumer-accepted components of future food systems.

### Author Contributions

Zewei Lu: investigation, visualization, writing – original draft. Zhuoer Chen: investigation, visualization. Dianqi Yang: visualization. Akhmad Awaludin Agustiar: visualization. Kailin Li: investigation. Hua Cai: investigation. Zhenni Zhu: conceptualization, writing – review and editing. Xiaoqiang Ma: conceptualization, supervision, project administration, writing – review and editing.

### Acknowledgments

This work was supported by the National Key R&D Program of China (2022YFD2101304), the Food Safety Risk Assessment Project from the National Health Commission of the PRC Specialty Laboratory of Food Safety Risk Assessment and Standard Development (RA-2024-2, RA-2025-2.1), the National Natural Science Foundation of China (22578270), and the General Project of Natural Science Foundation of Shanghai, Shanghai Municipal Science and Technology Commission (25ZR1401186). The authors would like to acknowledge the use of visual materials adapted from BioGDP.com for Figures 1, 2, 3, and 5 to facilitate the scientific illustration and conceptual clarity of this review. We thank Professor Long Liu from Jiangnan University for the valuable suggestions on manuscript preparation.

### Conflicts of Interest

The authors declare no conflicts of interest.

<!-- page 24 | read_via: text-layer -->

### References

Ahmad, M. I., S. Farooq, Y. Alhamoud, C. Li, and H. Zhang. 2023. “Soy Leghemoglobin: A Review of Its Structure, Production, Safety Aspects, and Food Applications.” Trends in Food Science & Technology 141: 104 199.

Ahmad, M. I., Y. Li, J. Pan, et al. 2024. “Collagen and Gelatin: Structure, Properties, and Applications in Food Industry.” International Journal of Biological Macromolecules 254: 128037.

Akberdin, I. R., M. Thompson, R. Hamilton, et al. 2018. “Methane Utilization in Methylomicrobium alcaliphilum 20ZR: A Systems Approach.” Scientific Reports 8: 2512.

Alcock, B. P., A. R. Raphenya, T. T. Lau, et al. 2020. “CARD 2020: Antibiotic Resistome Surveillance With the Comprehensive Antibiotic Resistance Database.” Nucleic Acids Research 48: D517–D525.
ANVISA. 2023. “RDC 839/2023 Updates Requirements for New Foods and Ingredients.” Accessed August 25, 2025. https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2023/anvisa-atualiza-regras-para-comprovar-seguranca-de-novos-alimentos-e-ingredientes .

Arora, I. 2013. “Chromatographic Methods for the Purification of Monoclonal Antibodies and Their Alternatives: A Review.” IJETAE 3: 475–481.

Banach, J. L., E. F. Hoek-van den Hil, and H. J. van der Fels-Klerx. 2020. “Food Safety Hazards in the European Seaweed Chain.” Comprehensive Reviews in Food Science and Food Safety 19: 332–364.

Barros, R. F., J. L. De Marco, L. C. Piva, C. M. Coelho, L. M. P. de Moraes, and F. A. Torres. 2025. “A Comparison of Different Constitutive Expression Systems for the Production of Bovine Chymosin in Komagataella phaffii .” Journal of Dairy Science 108: 12096–12107.

Bartula, K., M. Begley, N. Latour, and M. Callanan. 2023. “Growth of Food-Borne Pathogens Listeria and Salmonella and Spore-Forming Paenibacillus and Bacillus in Commercial Plant-Based Milk Alternatives.” Food Microbiology 109: 104143.
BBC News. 2023. “Why Singapore Is the Only Place in the World Selling Lab-Grown Meat.” Accessed August 25, 2025. https://www.bbc.com/news/business-65784505 .

Biermann, L., L. R. Tadele, E. H. Benatto Perino, R. Nicholson, L. Lilge, and R. Hausmann. 2025. “Recombinant Production of Bovine αS1-Casein in Genome-Reduced Bacillus subtilis Strain IIG-Bs-20-5-1.” Microorganisms 13: 60.

Blin, K., S. Shaw, H. E. Augustijn, et al. 2023. “antiSMASH 7.0: New and Improved Predictions for Detection, Regulation, Chemical Structures and Visualisation.” Nucleic Acids Research 51: W46–W50.

Block, H., B. Maertens, A. Spriestersbach, et al. 2009. “Immobilized-Metal Affinity Chromatography (IMAC): A Review.” Methods in Enzymology 463: 439–473.

Box, G. E., and K. B. Wilson. 1992. “On the Experimental Attainment of Optimum Conditions.” In Breakthroughs in Statistics: Methodology and Distribution , 270–310. Springer.

Brandt, K., and R. Barrangou. 2019. “Applications of CRISPR Technologies Across the Food Supply Chain.” Annual Review of Food Science and Technology 10: 133–150.

Caldwell, J. M., and E. C. Mills. 2023. “Safety, Nutrition and Sustainability of Plant-Based Meat Alternatives.” In Present Knowledge in Food Safety , 1016–1031. Academic Press.

Callewaert, L., and C. W. Michiels. 2010. “Lysozymes in the Animal Kingdom.” Journal of Biosciences 35: 127–160.

Camargo, A. P., S. Roux, F. Schulz, et al. 2024. “Identification of Mobile Genetic Elements With geNomad.” Nature Biotechnology 42: 1303–1312.
CFSA. 2024. “Notice on Improving the Safety Evaluation Data Requirements of “Three New Foods”.” Accessed August 25, 2025. https://www.cfsa.net.cn/zxdt/tzgg/2024/14077.shtml .

Chen, H., Y. Niu, L. Zhang, et al. 2025. “The Optimized Signal Peptide and Feeding Strategy to Enhance Secretory Expression of LegH in Komagataella phaffii .” Process Biochemistry 156: 255–262.

Chen, J., Z. Pan, L. Han, et al. 2021. “A Novel Bispecific Antibody Targeting CD3 and Lewis Y With Potent Therapeutic Efficacy Against Gastric Cancer.” Biomedicines 9: 1059.

Chisti, Y. 2007. “Biodiesel From Microalgae.” Biotechnology Advances 25: 294–306.

Choi, B. K., P. Bobrowicz, R. C. Davidson, et al. 2003. “Use of Combinatorial Genetic Libraries to Humanize N-Linked Glycosylation in the Yeast Pichia pastoris .” Proceedings of the National Academy of Sciences 100: 5022–5027.

Choi, B. K., and R. Jiménez-Flores. 1996. “Study of Putative Glycosylation Sites in Bovine β-Casein Introduced by PCR-Based Site-Directed Mutagenesis.” Journal of Agricultural and Food Chemistry 44: 358–364.

Choi, B. K., and R. Jiménez-Flores. 2001. “Expression and Purification of Glycosylated Bovine β-Casein (L70S/P71S) in Pichia pastoris .” Journal of Agricultural and Food Chemistry 49: 1761–1766.
CIRS/CFSN. 2025. “Directory Overview of List of Approved New Food Ingredients.” Accessed August 25, 2025. https://www.chinafooddb.com/directory-detail/chzp0hyoe800 .

Coelho, M. O., A. J. Monteyne, M. V. Dunlop, et al. 2020. “Mycoprotein as a Possible Alternative Source of Dietary Protein to Support Muscle and Metabolic Health.” Nutrition Reviews 78: 486–497.

Connor, A., C. Wigham, Y. Bai, et al. 2023. “Novel Insights Into Construct Toxicity, Strain Optimization, and Primary Sequence Design for Producing Recombinant Silk Fibroin and Elastin-Like Peptide in E. coli .” Metabolic Engineering Communications 16: e00219.

Connor, A., R. H. Zha, and M. Koffas. 2024. “Production and Secretion of Recombinant Spider Silk in Bacillus megaterium .” Microbial Cell Factories 23: 35.

Cui, S., X. Lv, G. Sun, et al. 2022. “Recent Advances and Prospects in Purification and Heterologous Expression of Lactoferrin.” Food Bioengineering 1: 58–67.

Dai, Z., L. Han, Z. Li, M. Gu, Z. Xiao, and F. Lu. 2022. “Combination of Chitosan, Tea Polyphenols, and Nisin on the Bacterial Inhibition and Quality Maintenance of Plant-Based Meat.” Foods 11: 1524.

Demain, A. L., and S. Sanchez. 2009. “Microbial Drug Discovery: 80 Years of Progress.” Journal of Antibiotics 62: 5–16.

Du, M., Z. Hou, L. Liu, et al. 2022. “Progress, Applications, Challenges and Prospects of Protein Purification Technology.” Frontiers in Bioengineering and Biotechnology 10: 2022.
EC 2015/2283. “Regulation (EU) 2015/2283 on Novel Foods.” EUR-Lex. Accessed August 25, 2025. https://eur-lex.europa.eu/eli/reg/2015/2283/oj/eng .

Echave, J., M. Fraga-Corral, P. Garcia-Perez, et al. 2021. “Seaweed Protein Hydrolysates and Bioactive Peptides: Extraction, Purification, and Applications.” Marine Drugs 19: 500.

Eckerstorfer, M. F., M. Engelhard, A. Heissenberger, S. Simon, and H. Teichmann. 2019. “Plants Developed by New Genetic Modification Techniques—Comparison of Existing Regulatory Frameworks in the EU and Non-EU Countries.” Frontiers in Bioengineering and Biotechnology 7: 26.
EFSA. 2023. “The Safety of Cell Culture-Derived Food—Ready for Scientific Evaluation.” Accessed August 25, 2025. https://www.efsa.europa.eu/en/news/safety-cell-culture-derived-food-ready-scientific-evaluation .
EFSA. 2024. “EFSA Scientific Colloquium 27: Cell Culture-Derived Foods and Food Ingredients.” Accessed Aug 25, 2025. https://efsa.onlinelibrary.wiley.com/doi/pdf/10.2903/sp.efsa.2024.EN-8664 .
EFSA. 2025a. “Novel Food.” Accessed Aug 25, 2025. https://www.efsa.europa.eu/en/topics/topic/novel-food .
EFSA. 2025b. “Guidance on the Characterisation of Microorganisms in Support of the Risk Assessment of Products Used in the Food Chain.” Accessed Dec 11, 2025. https://efsa.onlinelibrary.wiley.com/doi/epdf/10.2903/j.efsa.2025.9705 .

<!-- page 25 | read_via: text-layer -->

Elmore, J. R., G. N. Dexter, H. Baldino, et al. 2023. “High-Throughput Genetic Engineering of Nonmodel and Undomesticated Bacteria via Iterative Site-Specific Genome Integration.” Science Advances 9: eade 1285.

Eriksen, N. T. 2008. “Production of Phycocyanin—A Pigment With Applications in Biology, Biotechnology, Foods and Medicine.” Applied Microbiology and Biotechnology 80: 1–14.

Fan, D. D., Y. Luo, Y. Mi, X. X. Ma, and L. Shang. 2005. “Characteristics of Fed-Batch Cultures of Recombinant Escherichia coli Containing Human-Like Collagen cDNA at Different Specific Growth Rates.” Biotechnology Letters 27: 865–870.
FAO. 2017. “The Future of Food and Agriculture: Trends and Challenges.” Accessed March 25, 2026. https://www.fao.org/agrifood-economics/publications/detail/en/c/1475516 .
FAO and WHO. 2024. “Food Safety Aspects of Cell-Based Food and Precision Fermentation Derived Food Products.” Accessed August 25, 2025. https://www.fao.org/fao-who-codexalimentarius/sh-proxy/en/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FMeetings%252FCX-701-47%252FCRDs%252Fcac47_crd04x.pdf.
FDA. 2023. “Labeling of Plant‑Based Milk Alternatives & Voluntary Nutrient Statements.” Accessed Aug 25, 2025. https://www.federalregister.gov/documents/2023/02/23/2023-03513/ .
FDA. 2025. “Human Food Made With Cultured Animal Cells. Updated 7 Mar 2025.” Accessed Aug 25, 2025. https://www.fda.gov/food/food-ingredients-packaging/human-food-made-cultured-animal-cells .

Feldgarden, M., V. Brover, N. Gonzalez-Escalona, et al. 2021. “AMRFinderPlus and the Reference Gene Catalog Facilitate Examination of the Genomic Links among Antimicrobial Resistance, Stress Response, and Virulence.” Scientific Reports 11: 12728.

Fernandez, A., E. C. Mills, F. Koning, and F. J. Moreno. 2021. “Allergenicity Assessment of Novel Food Proteins: What Should be Improved?” Trends in Biotechnology 39: 4–8.
FoodNavigator-USA. 2024. “Imagindairy Receives GRAS Nod From FDA, Acquires Industrial-Scale Precision Fermentation Lines.” Accessed Aug 25, 2025. https://www.foodnavigator-usa.com/Article/2024/01/17/imagindairy-receives-gras-nod-from-fda-acquires-industrial-scale-precision-fermentation-lines/ .

Frank, D., Y. Oytam, J. Hughes, C. McDonnell, and R. Buckow. 2022. “Sensory Perceptions and New Consumer Attitudes to Meat.” In New Aspects of Meat Quality , 853–886. Elsevier.
FSANZ. 2022. “Approval Report—Application A1 186: Soy Leghemoglobin in Meat Analogue Products.” Accessed Aug 25, 2025. https://www.foodstandards.gov.au/sites/default/files/food-standards-code/applications/Documents/a1186-approval-report.pdf.

Gaj, T., C. A. Gersbach, and C. F. Barbas. 2013. “ZFN, TALEN, and CRISPR/Cas-Based Methods for Genome Engineering.” Trends in Biotechnology 31: 397–405.

Gamarra-Castillo, O., N. Echeverry-Montaña, A. Marbello-Santrich, M. Hernández-Carrión, and S. Restrepo. 2022. “Meat Substitute Development From Fungal Protein ( Aspergillus oryzae ).” Foods 11: 2940.

Ge, B., Z. Tang, F. Zhao, Y. Ren, Y. Yang, and S. Qin. 2005. “Scale-Up of Fermentation and Purification of Recombinant Allophycocyanin Over-Expressed in Escherichia coli .” Process Biochemistry 40: 3190–3195.

Geistlinger, T., R. P. Jhala, H. Jensen, and H. Meerman. 2022. “Recombinant Milk Proteins and Compositions Comprising the Same.” Google Patents.
GFI India. 2023. “Establishing a Regulatory Framework for a Sustainable Food Future in India: DBT’s Leadership and Foresight.” Accessed Aug 25, 2025. https://gfi-india.org/establishing-a-regulatory-framework-for-a-sustainable-food-future-in-india-dbts-leadership-and-foresight/ .

Ghosh, R. 2002. “Protein Separation Using Membrane Chromatography: Opportunities and Challenges.” Journal of Chromatography A 952: 13–27.

Ghouri, M. Z., N. Munawar, S. O. Aftab, and A. Ahmad. 2023. “Regulation of CRISPR Edited Food and Feed: Legislation and Future.” In GMOs and Political Stance , 261–287. Elsevier.

González-Chávez, S. A., S. Arévalo-Gallegos, and Q. Rascón-Cruz. 2009. “Lactoferrin: Structure, Function and Applications.” International Journal of Antimicrobial Agents 33: 301.e301–301.e308.

Gorissen, S. H., J. J. Crombag, J. M. Senden, et al. 2018. “Protein Content and Amino Acid Composition of Commercially Available Plant-Based Protein Isolates.” Amino Acids 50: 1685–1695.
GRAS Notice (GRN) No. 1001. “Myoglobin Preparation From a Strain of Pichia pastoris Expressing the Myoglobin Gene From Bos taurus .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1001 .
GRAS Notice (GRN) No. 1011. “Alpha-Amylase Enzyme Preparation Produced by Bacillus subtilis Strain AR-651 Expressing the Gene Encoding Alpha-Amylase From Thermoactinomyces vulgaris .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1011&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1011 .
GRAS Notice (GRN) No. 1061. “Deactivated Alkaline Serine Protease Produced by Bacillus licheniformis Strain CICC 10266.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1061&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1061 .
GRAS Notice (GRN) No. 1097. “Maltogenic Alpha-Amylase Enzyme Preparation Produced by Escherichia coli Expressing a Gene Encoding a Maltogenic Alpha-Amylase From Geobacillus stearothermophilus .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1097&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1097 .
GRAS Notice (GRN) No. 1142. “Brazzein Produced by Komagataella phaffii Expressing a Gene Encoding for Brazzein From Pentadiplandra brazzeana .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1142&sort=GRN_No&order=DESC&startrow=1&type=basic&search=Brazzein .
GRAS Notice (GRN) No. 1171. “Collagen Polypeptide Produced by Escherichia coli K-12 S9188.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1171&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1171 .
GRAS Notice (GRN) No. 1183. “Monellin Preparation Produced by Komagataella phaffii P-MON-040 Expressing a Gene Encoding for a Modified Monellin.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1183&sort=GRN_No&order=DESC&startrow=1&type=basic&search=monellin .
GRAS Notice (GRN) No. 1196. “Triacylglycerol Lipase Enzyme Preparation Produced by Trichoderma reesei Expressing a Gene Encoding an Engineered Triacylglycerol Lipase From Thermomyces lanuginosus .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1196&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1196 .
GRAS Notice (GRN) No. 1201. “Lipase Enzyme Preparation Produced by Komagataella phaffii Expressing a Gene Encoding Lipase From Yarrowia lipolytica .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1201&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1201 .
GRAS Notice (GRN) No. 1219. “Recombinant Bovine Lactoferrin Isolate Produced by Komagataella phaffii M020 Expressing the Gene Encoding Bovine Lactoferrin.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1219&sort=GRN_No&order=DESC&startrow=1&type=basic&search=1219 .
GRAS Notice (GRN) No. 1228. “β-Casein Produced by E. coli DSM 35048.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=1228&sort=GRN_No&order=DESC&startrow=1&type=basic&search=casein .
GRAS Notice (GRN) No. 737. “Soy Leghemoglobin Preparation From a Strain of Pichia pastoris .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=737 .
GRAS Notice (GRN) No. 738. “Thaumatin.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=738&sort=GRN_No&order=DESC&startrow=1&type=basic&search=Thaumatin .
GRAS Notice (GRN) No. 77. “Milk-Derived Lactoferrin.” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=77&sort=GRN_No&order=DESC&startrow=151&type=basic&search=77 .
GRAS Notice (GRN) No. 853. “Lysozyme Produced by Trichoderma reesei .” Accessed November 14, 2025. https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=853&sort=GRN_No&order=DESC&startrow=1&type=basic&search=853 .
Green Queen. 2023. “TurtleTree Obtains Self-Affirmed GRAS Status for Its Precision Fermentation Lactoferrin Protein.” Accessed Aug 25, 2025. https://www.greenqueen.com.hk/turtletree-fda-gras-precision-fermentation-lactoferrin-dairy-protein/ .

<!-- page 26 | read_via: text-layer -->

Gupta, A., and G. Rao. 2003. “A Study of Oxygen Transfer in Shake Flasks Using a Non-Invasive Oxygen Sensor.” Biotechnology and Bioengineering 84: 351–358.

Hafner, J., J. Payne, H. MohammadiPeyhani, V. Hatzimanikatis, and C. Smolke. 2021. “A Computational Workflow for the Expansion of Heterologous Biosynthetic Pathways to Natural Product Derivatives.” Nature Communications 12: 1760.

Hammad, H., M. Meihu, J. G. Jin GuoFeng, and H. L. He LiChao. 2017. “Nitroso-Hemoglobin Preparation and Meat Product Colorant Development.” Journal of Food Processing and Technology 8: 2.

Hargrove, M. S., J. K. Barry, E. A. Brucker, et al. 1997. “Characterization of Recombinant Soybean Leghemoglobin a and Apolar Distal Histidine Mutants.” Journal of Molecular Biology 266: 1032–1042.

He, H., S. Wu, M. Mei, et al. 2020. “A Combinational Strategy for Effective Heterologous Production of Functional Human Lysozyme in Pichia pastoris .” Frontiers in Bioengineering and Biotechnology 8: 2020.
Health Canada. 2020. “Soy Leghemoglobin (LegH) Preparation as an Ingredient in a Simulated Meat Product and Other Ground Beef Analogues.” Accessed Aug 25, 2025. https://www.canada.ca/en/health-canada/services/food-nutrition/genetically-modified-foods-other-novel-foods/approved-products/soy-leghemoglobin/document.html .

Heirendt, L., S. Arreckx, T. Pfau, et al. 2019. “Creation and Analysis of Biochemical Constraint-Based Models Using the COBRA Toolbox v. 3.0.” Nature Protocols 14: 639–702.

Hertzler, S. R., J. C. Lieblein-Boff, M. Weiler, and C. Allgeier. 2020. “Plant Proteins: Assessing Their Nutritional Quality and Effects on Health and Physical Function.” Nutrients 12: 3704.

Homma, T., S. Terui, F. Yokoyama, et al. 2023. “Simple Production of Resilin-Like Protein Hydrogels Using the Brevibacillus Secretory Expression System and Column-Free Purification.” Biotechnology and Bioengineering 120: 194–202.

Huang, Y., B. Zhou, Z. Chen, Y. Su, C. Cheng, and B. He. 2025. “Scale Up of Fermentation of Recombinant Escherichia coli for Efficient Production of Spider Drag Silk Protein MaSp1s and Its Dimers.” Microbial Cell Factories 24: 108.

Huggett, J. F. 2020. “The Digital MIQE Guidelines Update: Minimum Information for Publication of Quantitative Digital PCR Experiments for 2020.” Clinical Chemistry 66: 1012–1029.

Ito, K., T. Asakura, Y. Morita, et al. 2007. “Microbial Production of Sensory-Active Miraculin.” Biochemical and Biophysical Research Communications 360: 407–411.

Jia, L., T. Tu, Q. Huai, et al. 2017. “Enhancing Monellin Production by Pichia pastoris at Low Cell Induction Concentration via Effectively Regulating Methanol Metabolism Patterns and Energy Utilization Efficiency.” PLoS ONE 12: e0184602.

Jiang, L., S. Yu, H. Chen, and H. Pei. 2023. “Enhanced Phycocyanin Production From Spirulina subsalsa via Freshwater and Marine Cultivation With Optimized Light Source and Temperature.” Bioresource Technology 378: 129009.

Jiang, T., L. Chen, S. Jia, L. Chen, and Y. Ma. 2008. “High-Level Expression and Production of Human Lactoferrin in Pichia pastoris .” Dairy Science and Technology 88: 173–181.

Jimenez-Flores, R., T. Richardson, and L. F. Bisson. 1990. “Expression of Bovine. Beta.-Casein in Saccharomyces cerevisiae and Characterization of the Protein Produced In Vivo.” Journal of Agricultural and Food Chemistry 38: 1134–1141.

Jungbauer, A., and R. Hahn. 2009. “Ion-Exchange Chromatography.” Methods in Enzymology 463: 349–371.

Kaiser, W. M., and S. C. Huber. 2001. “Post-Translational Regulation of Nitrate Reductase: Mechanism, Physiological Relevance and Environmental Triggers.” Journal of Experimental Botany 52: 1981–1989.

Kamal, M. M., M. R. Ali, M. R. I. Shishir, M. Saifullah, M. R. Haque, and S. C. Mondal. 2019. “Optimization of Process Parameters for Improved Production of Biomass Protein from Aspergillus niger Using Banana Peel as a Substrate.” Food Science and Biotechnology 28: 1693–1702.

Kaneko, R. 2001. “Structure-Sweetness Relationship in Thaumatin: Importance of Lysine Residues.” Chemical Senses 26: 167–177.
Keller and Heckman. 2024. “Korea Releases Application Guidelines for Cell‑Cultured Food.” Accessed Aug 25, 2025. https://www.khlaw.com/insights/korea-releases-application-guidelines-cell-cultured-food .

Kennedy, M. J., S. L. Reader, R. J. Davies, D. A. Rhoades, and H. W. Silby. 1994. “The Scale Up of Mycelial Shake Flask Fermentations: A Case Study of Gamma Linolenic Acid Production by Mucor hiemalis IRL 51.” Journal of Industrial Microbiology 13: 212–216.

Khan, M., and C. Tripathi. 2011. “Optimization of Fermentation Parameters for Maximization of Actinomycin D Production.” Journal of Chemical and Pharmaceutical Research 3: 281–289.

Khazi, M. I., Z. Demirel, F. Liaqat, and M. C. Dalay. 2018. “Analytical Grade Purification of Phycocyanin From Cyanobacteria.” In Biofuels From Algae: Methods and Protocols , 173–179. Springer.

Khorshidian, N., E. Khanniri, M. R. Koushki, S. Sohrabvandi, and M. Yousefi. 2022. “An Overview of Antimicrobial Activity of Lysozyme and Its Functionality in Cheese.” Frontiers in Nutrition 9: 833618.

Kim, H. K., D. S. Chun, J. S. Kim, et al. 2006. “Expression of the Cationic Antimicrobial Peptide Lactoferricin Fused With the Anionic Peptide in Escherichia coli .” Applied Microbiology and Biotechnology 72: 330–338.

Kumar, A. 2019. “Application, Regulation, Ethical Concerns and Governance of Genome-Editing Technologies: An Overview.” Asian Biotechnology & Development Review 21: 33–56.

Kurihara, Y. 1992. “Characteristics of Antisweet Substances, Sweet Proteins, and Sweetness-Inducing Proteins.” Critical Reviews in Food Science and Nutrition 32: 231–252.

Lei, T., L. Ye, Y. Pei, H. Sun, and C. Guo. 2025. “Applications of Elastin in Cosmetics: Prospects and Challenges.” Cosmetics 12, no. 1: 18.

Leng, G., and J. W. Hall. 2021. “Where Is the Planetary Boundary for Freshwater Being Exceeded Because of Livestock Farming?” Science of the Total Environment 760: 144035.

<!-- page 27 | read_via: text-layer -->

Li, C., D. Xu, Z. Xiong, et al. 2022. “Optimization of the Fermentative Production of Rhizomucor Miehei Lipase in Aspergillus oryzae by Controlling Morphology.” Bioengineering 9: 610.

Li, L., D. Fan, X. Ma, J. Deng, and J. He. 2015. “High-Level Secretory Expression and Purification of Unhydroxylated Human Collagen α1(III) Chain in Pichia pastoris GS115.” Biotechnology and Applied Biochemistry 62: 467–475.

Li, X., L. Staszewski, H. Xu, K. Durick, M. Zoller, and E. Adler. 2002. “Human Receptors for Sweet and Umami Taste.” Proceedings of the National Academy of Sciences 99: 4692–4696.

Linder, T. 2023. “Beyond Agriculture—How Microorganisms Can Revolutionize Global Food Production.” ACS Food Science & Technology 3: 1144–1152.

Liu, D., R. Schmid, and M. Rusnak. 2006. “Functional Expression of Candida antarctica Lipase B in the Escherichia coli Cytoplasm—A Screening System for a Frequently Used Biocatalyst.” Applied Microbiology and Biotechnology 72: 1024–1032.

Liu, F., Y. Wang, Y. Wang, et al. 2025. “Efficient Synthesis of High-Active Multi-Subunit Hemoglobins Through Balanced Expression of Globins and Robust Heme-Supply in Saccharomyces cerevisiae .” Bioresource Technology 426: 132387.

Liu, J., Q. Han, Q. Cheng, et al. 2020. “Efficient Expression of Human Lysozyme Through the Increased Gene Dosage and Co-Expression of Transcription Factor Hac1p in Pichia pastoris .” Current Microbiology 77: 846–854.

Liu, J., D. Yan, and S. Zhao. 2015. “Expression of Monellin in a Food-Grade Delivery System in Saccharomyces cerevisiae .” Journal of the Science of Food and Agriculture 95: 2646–2651.

Łojewska, E., T. Kowalczyk, S. Olejniczak, and T. Sakowicz. 2016. “Extraction and Purification Methods in Downstream Processing of Plant-Based Recombinant Proteins.” Protein Expression and Purification 120: 110–117.

Lombraña, M., F. J. Moralejo, R. Pinto, and J. F. Martín. F. 2004. “Modulation of Aspergillus awamori Thaumatin Secretion by Modification of bipA Gene Expression.” Applied and Environmental Microbiology 70: 5145– 5152.

London, A. S., K. Mackay, M. Lihon, Y. He, and B. R. Alabi. 2014. “Gel Filtration Chromatography as a Method for Removing Bacterial Endotoxin From Antibody Preparations.” Biotechnology Progress 30: 1497–1501.

Lu, Z., H. Jiang, H. I. Hamouda, T. Wang, Y. Dong, and X. Mao. 2022. “Biochemical Characterization of a Cold-Adapted λ-Carrageenase OUC-CglA From Maribacter vaceletii : An Efficient Tool for λ-Carrageenan Degradation.” Journal of Agricultural and Food Chemistry 70: 12135– 12142.

Lu, Z., C. Lv, Z. Chen, D. Yang, R. Gan, and X. Ma. 2025. “Biochemical Characterization and Optimized Production of Vigna angularis Hemoglobin in Pichia pastoris .” Food Bioscience 75: 108110.

Lu, Z., C. Lv, Z. Chen, Z. Zhu, and X. Ma. 2026. “A Modular Single- and Dual-Gene Expression Toolkit for Kluyveromyces marxianus .” World Journal of Microbiology and Biotechnology 42: 54.

Ma, E. J., E. Siirola, C. Moore, et al. 2021. “Machine-Directed Evolution of an Imine Reductase for Activity and Stereoselectivity.” ACS Catalysis 11: 12433–12445.

Ma, X., G. Gözaydın, H. Yang, et al. 2020. “Upcycling Chitin-Containing Waste Into Organonitrogen Chemicals via an Integrated Process.” Proceedings of the National Academy of Sciences 117: 7719–7728.

Ma, X., H. Liang, S. Panda, V. K. Y. Fung, J. F. J. Zhou, and K. Zhou. 2022. “C2 Feedstock-Based Biomanufacturing of Value-Added Chemicals.” Current Opinion in Biotechnology 73: 240–245.

Ma, X., Y. Liu, Q. Li, et al. 2016. “Expression, Purification and Identification of a Thermolysin-Like Protease, Neutral Protease I, From Aspergillus oryzae With the Pichia pastoris Expression System.” Protein Expression and Purification 128: 52–59.
Manfrão-Netto, J. H. C., A. M. V. Gomes, and N. S. Parachin. 2019. “Advances in Using Hansenula polymorpha as Chassis for Recombinant Protein Production.” Frontiers in Bioengineering and Biotechnology 7: 94.

Mankad, A., and L. Carter. 2025. “Primary Carers’ Readiness for Human Lactoferrin in Infant Formula Using Precision Fermentation.” Future Foods 11: 100526.

Masuda, T., N. Ide, K. Ohta, and N. Kitabatake. 2010. “High-Yield Secretion of the Recombinant Sweet-Tasting Protein Thaumatin I.” Food Science and Technology Research 16: 585–592.

Mattick, C. S. 2018. “Cellular Agriculture: The Coming Revolution in Food Production.” Bulletin of the Atomic Scientists 74: 32–35.

Matulis, D. 2016. “Selective Precipitation of Proteins.” Current Protocols in Protein Science 83: 4.5.1–4.5.37.

Meng, J., Y. Qiu, and S. Shi. 2020. “CRISPR/Cas9 Systems for the Development of Saccharomyces cerevisiae Cell Factories.” Frontiers in Bioengineering and Biotechnology 8: 594347.

Meyer, A., N. Meijer, E. Hoek-Van den Hil, and H. Van der Fels-Klerx. 2021. “Chemical Food Safety Hazards of Insects Reared for Food and Feed.” Journal of Insects as Food and Feed 7: 823–831.

Mishyna, M., J. K. Keppler, and J. Chen. 2021. “Techno-Functional Properties of Edible Insect Proteins and Effects of Processing.” Current Opinion in Colloid & Interface Science 56: 101508.

Monteiro, C. A., G. Cannon, M. Lawrence, M. D. Costa Louzada, and P. Pereira Machado. 2019. Ultra-Processed Foods, Diet Quality, and Health Using the NOVA Classification System , 48. FAO.

Nagata, K., N. Hongo, Y. Kameda, et al. 2013. “The Structure of Brazzein, a Sweet-Tasting Protein From the Wild African Plant Pentadiplandra brazzeana .” Acta Crystallographica Section D Biological Crystallography 69: 642–647.

Nakajima, K., T. Asakura, J. Maruyama, et al. 2006. “Extracellular Production of Neoculin, a Sweet-Tasting Heterodimeric Protein With Taste-Modifying Activity, by Aspergillus oryzae .” Applied and Environmental Microbiology 72: 3716–3723.
New Culture. 2023. ““GRAS” for New Culture Animal-Free Casein.” Accessed November 14, 2025. https://www.newculture.com/blog/gras-for-new-culture-animal-free-casein .
New Protein Network. 2022. “Perfect Day Launches Two Protein Supplements Made With Cow-Free Whey.” Accessed November 14, 2025.
NHC. 2013. “Administrative Measures for Safety Review of New Food Raw Materials.” Accessed November 14, 2025. https://www.nhc.gov.cn/wjw/c100221/202201/0bbea384f540430485b886edba385559.shtml .
NHC. 2025. “CIRS/CFSN Compiled Approval List of New Food Ingredients.” Accessed August 25, 2025. https://fooddb.cirs-group.com/inv/chzp0hyoe800/NfMaterial .

Nielsen, K. M., T. Bøhn, and J. P. Townsend. 2014. “Detecting Rare Gene Transfer Events in Bacterial Populations.” Frontiers in Microbiology 4: 415.

Ninomiya, K. 2002. “Umami: A Universal Taste.” Food Reviews International 18: 23–38.

O’Kennedy, R. D., J. M. Ward, and E. Keshavarz-Moore. 2003. “Effects of Fermentation Strategy on the Characteristics of Plasmid DNA Production.” Biotechnology and Applied Biochemistry 37: 83–90.
Oobli. 2023. “Oobli Expands Novel Sweet Protein Platform With FDA GRAS Status for Monellin.” Accessed August 25, 2025. https://oobli.com/blogs/press/oobli-expands-novel-sweet-protein-platform-with-fda-gras-status-for-monellin?srsltid=AfmBOoq5jkN-rSrhFqb6W56tfM3gCdKRItzBL1PEtfoaZXPNZ99s2L38 .

Park, S. W., B. H. Kang, H. M. Lee, et al. 2021. “Efficient Brazzein Production in Yeast ( Kluyveromyces lactis ) Using a Chemically Defined Medium.” Bioprocess and Biosystems Engineering 44: 913–925.

<!-- page 28 | read_via: text-layer -->

Penha, C. B., H. G. Falcão, E. I. Ida, P. Speranza, and L. E. Kurozawa. 2020. “Enzymatic Pretreatment in the Extraction Process of Soybean to Improve Protein and Isoflavone Recovery and to Favor Aglycone Formation.” Food Research International 137: 109624.
Perfect Day. 2022. “All About GRAS: A Regulatory Framework for Ensuring Food Safety.” Accessed August 25, 2025. https://perfectday.com/blog/all-about-gras-a-regulatory-framework-for-ensuring-food-safety/ .

Philippot, L., J. M. Raaijmakers, P. Lemanceau, and W. H. Van Der Putten. 2013. “Going Back to the Roots: The Microbial Ecology of the Rhizosphere.” Nature Reviews Microbiology 11: 789–799.

Poore, J., and T. Nemecek. 2018. “Reducing Food’s Environmental Impacts Through Producers and Consumers.” Science 360: 987–992.

Post, M. J., and J. F. Hocquette. 2017. “New Sources of Animal Proteins: Cultured Meat.” In New Aspects of Meat Quality , 425–441. Elsevier.

Qin, Y., X. Xiao, J.-P. Wigneron, et al. 2021. “Carbon Loss from Forest Degradation Exceeds That From Deforestation in the Brazilian Amazon.” Nature Climate Change 11: 442–448.

Queiroz, J., C. Tomaz, and J. Cabral. 2001. “Hydrophobic Interaction Chromatography of Proteins.” Journal of Biotechnology 87: 143–159.

Reid, J., J. Ni, A. Chen, et al. 2025. “Exploration of Alternative Microfiltration Modalities for the Harvest and Clarification of Diverse Recombinant Proteins From High-Density E. coli Culture and Lysate Using Hollow Fibre, Flat Sheet Cassette, and Vibro Membrane Filtration Technologies.” Journal of Industrial Microbiology and Biotechnology 52: kuaf008.
Remilk. 2022. “Remilk Secures Self-Affirmed GRAS for Non-Animal, Real Dairy Protein.” Accessed August 25, 2025. https://www.remilk.com/newsroom/remilk-secures-self-affirmed-gras-for-non-animal-real-dairy-protein-2 .

Reyes, T. F., Y. Chen, R. Z. Fraser, T. Chan, and X. Li. 2021. “Assessment of the Potential Allergenicity and Toxicity of Pichia Proteins in a Novel Leghemoglobin Preparation.” Regulatory Toxicology and Pharmacology 119: 104817.

Ritala, A., S. T. Häkkinen, M. Toivari, and M. G. Wiebe. 2017. “Single Cell Protein—State-of-the-Art, Industrial Landscape and Patents 2001–2016.” Frontiers in Microbiology 8: 2009.

Rong, W., X. Wang, Z. Shi, et al. 2025. “Systematic Engineering of Komagataella phaffii for Efficient Production of Sweet-Tasting Protein Brazzein.” Biotechnology Journal 20: e70046.

Royce, J., J. Liderfelt, and C. Robinson. 2018. “Filtration Methods for Use in Recovery Processes.” In Biopharmaceutical Processing , 295–315. Elsevier.

Samarasiri, M., K. F. Chai, and W. N. Chen. 2023. “Forward-Looking Risk Assessment Framework for Novel Foods.” Food and Humanity 1: 500– 513.

Saravanan, T. S., V. Gopikrishnan, R. Manikkam, et al. 2024. Translational Research in Biomedical Sciences: Recent Progress and Future Prospects , 235– 250. Springer.

Schumann, W. 2007. “Production of Recombinant Proteins in Bacillus subtilis .” Advances in Applied Microbiology 62: 137–189.

Seo, S. J., G. Das, H. S. Shin, and J. K. Patra. 2023. “Silk Sericin Protein Materials: Characteristics and Applications in Food-Sector Industries.” International Journal of Molecular Sciences 24: 4951.

Sha, L., and Y. L. Xiong. 2020. “Plant Protein-Based Alternatives of Reconstructed Meat: Science, Technology, and Challenges.” Trends in Food Science & Technology 102: 51–61.

Shankar, S., and M. A. Hoyt. 2016. Expression Constructs and Methods of Genetically Engineering Methylotrophic Yeast Such as Pichia pastoris . Impossible Foods Inc.

Shao, Y., C. Xue, W. Liu, et al. 2022. “High-Level Secretory Production of Leghemoglobin in Pichia pastoris Through Enhanced Globin Expression and Heme Biosynthesis.” Bioresource Technology 363: 127884.

Sharififar, F., A. Ashrafzadeh, and M. Kavirimanesh Khanaman. 2022. “A Review of Natural Peptide Sweeteners.” International Journal of Peptide Research and Therapeutics 28: 158.
Singapore Food Agency. 2025a. “Overview of Novel Food Regulatory Framework.” Accessed August 25, 2025. https://www.sfa.gov.sg/regulatory-standards-frameworks-guidelines/novel-food-framework/overview-of-novel-food-regulatory-framework .
Singapore Food Agency. 2025b. “Guidelines on Novel Food (Incl. Self‑Assessment Checklists).” Accessed August 25, 2025. https://www.sfa.gov.sg/regulatory-standards-frameworks-guidelines/novel-food-framework/guidelines-on-novel-food .

Singh, V., M. Khan, S. Khan, and C. Tripathi. 2009. “Optimization of Actinomycin V Production by Streptomyces triostinicus Using Artificial Neural Network and Genetic Algorithm.” Applied Microbiology and Biotechnology 82: 379–385.

Smith, N. W., A. C. Dave, J. P. Hill, and W. C. McNabb. 2022. “Nutritional Assessment of Plant-Based Beverages in Comparison to Bovine Milk.” Frontiers in Nutrition 9: 957486.

Smyth, S. J. 2019. Regulation of Genome Editing in Plant Biotechnology: A Comparative Analysis of Regulatory Frameworks of Selected Countries and the EU , 111–135. Springer International Publishing.

Superti, F. 2020. “Lactoferrin from Bovine Milk: A Protective Companion for Life.” Nutrients 12: 2562.

Teng, T. S., Y. L. Chin, K. F. Chai, and W. N. Chen. 2021. “Fermentation for Future Food Systems.” EMBO Reports 22: e52680.
Thailand FDA. 2025. “Notification of the Ministry of Public Health (No.377) B.E. 2559 (2016) Re: Designation of Requirements and Conditions for Import Food with Risk from Bovine Spongiform Encephalopathy.” Accessed August 25, 2025. https://en.fda.moph.go.th/cat2-health-products/nmp-143 .
Thailand FDA. 2016. “Notification No. 376: Novel Food.” Accessed August 25, 2025. https://exfood.fda.moph.go.th/law/data/announ_moph/V.English/No.376_Re_Novel_food.pdf.

Thammasena, R., C. W. Fu, J. H. Liu, and D. C. Liu. 2020. “Evaluation of Nutrient Content, Physicochemical and Functional Properties of Desalted Duck Egg White by Ultrafiltration as Desalination.” Animal Science Journal 91: e13339.

Tian, T., X. Wu, P. Wu, et al. 2024. “High-Level Expression of Leghemoglobin in Kluyveromyces marxianus by Remodeling the Heme Metabolism Pathway.” Frontiers in Bioengineering and Biotechnology 11: 2023.

Tuomisto, H. L., and M. J. Teixeira de Mattos. 2011. “Environmental Impacts of Cultured Meat Production.” Environmental Science & Technology 45: 6117–6123.
UK FSA. 2025. “Novel Foods Authorisation Guidance.” Accessed 25 August, 2025. https://www.food.gov.uk/business-guidance/regulated-products/novel-foods-guidance .
UK Legislation. 2015. “Regulation (EU) 2015/2283 in GB.” Accessed 25 August, 2025. https://www.legislation.gov.uk/eur/2015/2283/contents .

UN, P. 2019. World Population Prospects 2019 . United Nations Department of Economic and Social Affairs, Population Division.
USDA. 2019. “USDA and FDA Announce a Formal Agreement to Regulate Cell‑Cultured Food Products From Cell Lines of Livestock and Poultry.” Accessed August 25, 2025. https://www.usda.gov/about-usda/news/press-releases/2019/03/07/usda-and-fda-announce-formal-agreement-regulate-cell-cultured-food-products-cell-lines-livestock-and .

Vaidya, R., P. Vyas, and H. Chhatpar. 2003. “Statistical Optimization of Medium Components for the Production of Chitinase by Alcaligenes xylosoxydans .” Enzyme and Microbial Technology 33: 92–96.

Van de Laar, T., C. Visser, M. Holster, et al. 2007. “Increased Heterologous Protein Production by Saccharomyces cerevisiae Growing on Ethanol as Sole Carbon Source.” Biotechnology and Bioengineering 96: 483–494.

<!-- page 29 | read_via: text-layer -->

Wang, S., Z. Yin, Y. Fan, et al. 2025. “Engineering Corynebacterium glutamicum With Effective Heme Supply for the Synthesis of High-Activity Hemoglobins and Myoglobins.” Journal of Agricultural and Food Chemistry 73: 15235–15244.

Wang, X., K. Xia, X. Yang, and C. Tang. 2019. “Growth Strategy of Microbes on Mixed Carbon Sources.” Nature Communications 10: 1279.

Wang, Y., D. Kubiczek, F. Horlamus, et al. 2021. “Bioconversion of Lignocellulosic ‘Waste’ to High-Value Food Proteins: Recombinant Production of Bovine and human αS1 -Casein Based on Wheat Straw Lignocellulose.” GCB Bioenergy 13: 640–655.

Wang, Y., Q. Meng, W. Gao, J. Hou, and Z. Ahmed. 2011. “Expression and Purification of Beefy Meaty Peptide in Pichia pastoris .” Korean Journal of Chemical Engineering 28: 848–852.

Wang, Y., W. Wu, R. Liu, H. Chen, and H. Gao. 2025. “Silk Protein Functionalized Coatings and Films as a Novel Biomaterial for Fruit and Vegetable Preservation: Current State and Future Prospects.” Current Opinion in Food Science 64: 101329.

Ward, O., W. Qin, J. Dhanjoon, J. Ye, and A. Singh. 2005. “Physiology and Biotechnology of Aspergillus .” Advances in Applied Microbiology 58: 1–75.

Wells, J. M., and A. Mercenier. 2003. “Lactic Acid Bacteria as Mucosal Delivery vehicles.” In Genetics of Lactic Acid Bacteria , 261–290. Springer.

Wick, R. R., L. M. Judd, L. T. Cerdeira, et al. 2021. “Trycycler: Consensus Long-read Assemblies for Bacterial Genomes.” Genome Biology 22: 266.

Wilken, L. R., and Z. L. Nikolov. 2011. “Process Evaluations and Economic Analyses of Recombinant Human Lysozyme and Hen Egg-White Lysozyme Purifications.” Biotechnology Progress 27: 733–743.

Wu, J. M., S. Y. Wang, and W. C. Fu. 2012. “Lower Temperature Cultures Enlarge the Effects of Vitreoscilla Hemoglobin Expression on Recombinant Pichia pastoris .” International Journal of Molecular Sciences 13: 13212–13226.
Wu, Y. 2020. “Microbial Expression and High-Density Fermentation Optimization of Umami Peptides.” Master’s thesis, Xihua University. China National Knowledge Infrastructure. https://kns.cnki.net/kcms2/article/abstract?v=2yANmoQUOTN7OtHW8LUtGS3N779MSM9KK3HUUTR8zE9-Qg48cD3OVnIGItOUctNT3JB97bVZEgLoUtyjUCOqbOKSxW52_sTTznvGVVMFU_cJrHQb9p9ieRK-QjMGLcqQhZULSr7TaPkRt_aFhilBlr3OLHKNsR6QP_ki5tjThRvxUw_obF4aoX8uGkiRqW_k&uniplatform=NZKPT&language=CHS .

Xiong, J., L. Liu, W. Yu, et al. 2025. “Efficiently Scaled-Up Production of Recombinant Human Elastin-Like Polypeptides Using Multiple Optimization Strategies.” Journal of Biotechnology 401: 32–47.

Xue, J., J. Zhou, J. Li, et al. 2023. “Systematic Engineering of Saccharomyces cerevisiae for Efficient Synthesis of Hemoglobins and Myoglobins.” Bioresource Technology 370: 128556.

Yang, D., C. Li, L. Li, S. Chen, X. Hu, and H. Xiang. 2022. “Taste Mechanism of Umami Peptides from Chinese Traditional Fermented Fish (Chouguiyu) Based on Molecular Docking Using Umami Receptor T1R1/T1R3.” Food Chemistry 389: 133019.

Yen, C.-C., P.-Y. Wu, H. Ou-Yang, et al. 2024. “Production of Bioactive Porcine Lactoferrin through a Novel Glucose-Inducible Expression System in Pichia pastoris : Unveiling Antimicrobial and Anticancer Functionalities.” International Journal of Molecular Sciences 25: 1818.

Younes, M., G. Aquilina, EFSA Panel on Food Additives and Flavourings (FAF). et al. 2021. “Re-Evaluation of Thaumatin (E 957) as Food Additive.” EFSA Journal 19: e06884.

Zani, S., F. Asri, N. Azmi, H. Yussof, and M. Zahari. 2019. “Optimization of Process Parameters for Bioethanol Production From Oil Palm Frond Juice by Saccharomyces cerevisiae Using Response Surface Methodology as a Tool.” In IOP Conference Series: Materials Science and Engineering , Vol. 702, 012003. IOP Publishing.

Zhang, J., S. D. Petersen, T. Radivojevic, et al. 2020. “Combining Mechanistic and Machine Learning Models for Predictive Engineering and Optimization of Tryptophan Metabolism.” Nature Communications 11: 4880.
Zhang, K., R. Tan, D. Yao, L. Su, Y. Xia, and J. Wu. 2021. “Enhanced Production of Soluble Pyrococcus furiosus α-Amylase in Bacillus subtilis Through Chaperone Co-Expression, Heat Treatment and Fermentation Optimization.” Journal of Microbiology and Biotechnology 31: 570–583.

Zhang, M., M. B. Holowko, H. Hayman Zumpe, and C. S. Ong. 2022. “Machine Learning Guided Batched Design of a Bacterial Ribosome Binding Site.” ACS Synthetic Biology 11: 2314–2326.

Zhang, Y., X. Wang, B. Han, C. Yao, Q. Liu, and M. Cai. 2025. “Engineered Folding and Secretion for Expression Improvement of α-Amylase in Komagataella phaffii .” Food Bioengineering 4: 3–14.

Zhang, Y., F. Ye, T. Zhang, et al. 2021. “Structural Basis of Ketamine Action on Human NMDA Receptors.” Nature 596: 301–305.

Zhao, M., X. Xu, and B. Liu. 2018. “Structure Basis of the Improved Sweetness and Thermostability of a Unique Double-Sites Single-Chain Sweet-Tasting Protein Monellin (MNEI) Mutant.” Biochimie 154: 156–163.

Zhao, X., J. Zhou, G. Du, and J. Chen. 2021. “Recent Advances in the Microbial Synthesis of Hemoglobin.” Trends in Biotechnology 39: 286–297.

Zhao, Z., J. Deng, and D. Fan. 2023. “Green Biomanufacturing in Recombinant Collagen Biosynthesis: Trends and Selection in Various Expression Systems.” Biomaterials Science 11: 5439–5461.

Zhou, W. J., J. K. Yang, L. Mao, and L. H. Miao. 2015. “Codon Optimization, Promoter and Expression System Selection That Achieved High-Level Production of Yarrowia lipolytica Lipase in Pichia pastoris .” Enzyme and Microbial Technology 71: 66–72.

Zhu, F., F. Liu, B. Wu, and B. He. 2016. “Efficient Extracellular Expression of Metalloprotease for Z-Aspartame Synthesis.” Journal of Agricultural and Food Chemistry 64: 9631–9638.

Zhu, W., M. Han, Y. Bu, et al. 2024. “Plant Polyphenols Regulating Myoglobin Oxidation and Color Stability in Red Meat and Certain Fish: A Review.” Critical Reviews in Food Science and Nutrition 64: 2276–2288.

Zhuang, M., L. Lin, M. Zhao, et al. 2016. “Sequence, Taste and Umami-Enhancing Effect of the Peptides Separated From Soy Sauce.” Food Chemistry 206: 174–181.
