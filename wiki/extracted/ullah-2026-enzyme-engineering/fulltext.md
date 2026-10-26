# Full text — ullah-2026-enzyme-engineering

Source file: `10 AI driven biocatalyst design.pdf`. Page markers give the 1-based PDF page index. Built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2), then checked and corrected against page renders (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

## Enzyme Engineering: From Classical Strategies to AI-Driven Biocatalyst Design

Mati Ullah, Muhammad Rizwan, Vivian Andoh, Ali Raza, Muhammad Naeem, Muhammad Ihtesham Waheed, and Yong Chen*

Cite This: J. Agric. Food Chem. 2026, 74, 24761−24780 Read Online

ACCESS Metrics & More Article Recommendations

ABSTRACT: Nowadays, enzyme engineering has moved from traditional structure-based mutagenesis and directed evolution to data-intensive, AI-assisted design paradigms that involve the rapid discovery and optimization of biocatalysts. Whereas classical approaches relied on rational design and experimental screening, advances in high-throughput sequencing, modeling, and machine learning have enabled predictive exploration of sequence−structure−function relationships in enzymes. Importantly, the latest protein language models and deep learning approaches enable accurate prediction of mutational outcomes, stability engineering, and functional annotation at an unprecedented scale. Generative AI models also enable the design of novel enzymes by predicting protein sequences with tailored catalytic functions and broadened substrate specificity. AI combined with design−build−test−learn (DBTL) automation and synthetic biology has enabled the creation of closed-loop engineering workflows for rapid, iterative optimization. This review examines enzyme engineering from classical methods to AI-assisted biocatalyst development, highlighting key advances, challenges, and emerging trends in autonomous laboratories, sustainable biocatalysis, and computational protein design. KEYWORDS: directed evolution, machine learning, artificial intelligence, protein design, biocatalysis

### 1. INTRODUCTION

Enzymes serve as highly efficient, selective biological catalysts, playing a crucial role in nearly all biological processes.1,2 Because of their remarkable catalytic efficiency, enzymes have been utilized across a diverse range of industries. They facilitate almost every chemical reaction that transpires in biological systems, allowing these systems to maintain their functionality.3,4 The outstanding catalytic capabilities of these biological molecules, combined with their low energy demands, eco-friendliness, and high specificity, have made enzymes essential components in numerous sectors.5,6 These sectors encompass, but are not limited to, phytopharmaceuticals, food processing, chemical manufacturing, textile production, bioenergy, waste management, and many others.7−23 Consequently, enzyme biocatalysis has emerged as a cornerstone of a sustainable and dynamic bioeconomy.24−30

Nonetheless, despite these benefits, naturally occurring enzymes sometimes exhibit limits when used in non-native environments. The majority of these naturally occurring enzymes were initially evolved in highly controlled environments, e.g., inside cells, where parameters such as temperature, solvents, concentrations, and cofactors remain relatively consistent.31−33 It is, however, possible for industry to involve conditions such as very high pH values, very high temperatures, organic solvents, etc., where such enzymes may not function, thereby impairing their stability, activity, or specificity for substrates.34 Additionally, naturally occurring enzymes may not be very specific, thereby limiting their use for synthetic products, such as those used in the biopharmaceutical and chemical industries.35 All of these limitations have therefore spurred the need for strategies to engineer these enzymes, thereby improving their stability, specificity, activity, and even existence.36−41

Enzyme engineering employs various techniques to alter enzyme structure and sequence to maximize the expression of desired characteristics. Initially, enzyme engineering was based on rational engineering, using biochemical information available at the time for introducing targeted mutations into regions such as the active site and structural motifs.42−47 Despite its ability to produce excellent results, rational engineering for enzyme engineering restrains itself to the availability of detailed mechanistic information on how enzymes function.48,49 To solve these problems, directed evolution has come about. Directed evolution is considered revolutionary as it uses innovative scientific techniques to mimic natural selection. It has been remarkably productive, enabling researchers to identify mutations that improve the function of these enzymes without prior knowledge of the mechanisms. Directed evolution is considered the most important technique so far, capable of producing functional <!-- page 2 continues this paragraph | read_via: text-layer --> enzymes with increased thermostability, specificity, and activity.36,50

[^fn-1]: Page 1 front matter, printed at the foot of the right column: Received: March 22, 2026 Revised: July 12, 2026 Accepted: July 17, 2026 Published: August 7, 2026

[^fn-2]: Page 1 footer: © 2026 American Chemical Society

<!-- page 2 | read_via: text-layer -->

> **Figure 1.** Evolution of enzyme engineering: from classical to AI-driven design. Chronological overview illustrating the transition from classical structure-guided engineering and directed evolution to modern AI-driven and automated design−build−test−learn (DBTL) workflows for biocatalyst development. Created with BioRender.com. → `figures/fig-1.md`

As the discipline of enzyme engineering matured, semirational protein engineering strategies were developed, where the advantages of both rational design and random mutagenesis are capitalized upon.51,52 This has also led to faster development in enzyme engineering, owing to advances in molecular biology tools such as the construction of synthetic genes, modular cloning systems, and high-throughput screening technologies, enabling faster design, build, and test cycles in enzyme engineering.38,53 High-throughput screening technologies, along with microfluidics and cell-free expression systems, can currently screen thousands to millions of enzyme variants, opening up the modulation of these large landscapes of evolution.54,55

Over the past years, the rise of computational modeling and the use of machine learning algorithms have transformed the field of enzyme engineering to a great extent. Researchers are now able to efficiently predict and design enzymes using the new era of computational modeling and machine learning algorithms.56,57 It is now possible to examine enzyme−substrate interactions in greater detail and more efficiently. The discovery of deep learning algorithms and protein language models has also transformed the whole field of enzyme engineering. With recent breakthroughs in protein language models and deep learning algorithms, it is now possible to efficiently predict and design proteins.58,59 The discovery of structure prediction algorithms and generative AI models has also transformed the field of enzyme engineering.58,60

The combination of artificial intelligence, synthetic biology, and automation in laboratory settings is believed to usher in a new age of enzyme technology characterized by a novel closed-loop optimization. This advancement employs the fusion of computational and learning models to facilitate the creation of candidate enzymes via robotics and testing. Such interdisciplinary integration is transforming enzyme engineering from a process reliant on trial and error to one grounded in prediction and rationale.58,61

This review critically examines the transition from classical enzyme engineering to modern AI-assisted biocatalyst development. While several reviews have addressed either classical enzyme engineering or AI tools in isolation, this review provides an integrated critical framework that (1) maps the transition between these paradigms and evaluates their comparative maturity; (2) critically assesses the gap between AI tool capabilities and current claims; and (3) positions closed-loop design-build-test-learn (DBTL) workflows as the conceptual and practical bridge between classical and AI-assisted enzyme engineering. We explicitly distinguish established, experimentally validated capabilities from emerging and aspirational approaches, with particular attention to data quality and validation constraints as key rate-limiting factors in translating the AI promise to engineering practice. This conceptual progression from classical methodologies to modern AI-assisted workflows is summarized in Figure 1, highlighting the chronological and technological evolution of the enzyme engineering. There is a special focus on the shift toward more predictive design, the inclusion of high-throughput screening techniques, and the emergence of new roles for engineered enzymes in food and pharmaceutical technology,62−65 as well as in sustainable industrial biotechnologies.66

### 2. CLASSICAL STRATEGIES IN ENZYME ENGINEERING

Classical enzyme engineering strategies laid the foundation for modern biocatalyst development by enabling the tailoring of enzyme performance through sequence- and structure-based modifications. Before the advent of artificial intelligence in the discipline of biochemistry, it can be stated with certainty that <!-- page 3 continues this paragraph | read_via: text-layer --> enzyme optimization using various methodologies followed classical strategies, namely, rational approaches, directed evolution, and the semirational method.58,67,68 These methodologies remain just as valid today as they were many decades ago and played a vital role in the development of the field of biocatalysis. The key differences in design principles, mutation strategies, and screening requirements among these approaches are illustrated in Figure 2.

<!-- page 3 | read_via: text-layer -->

> **Figure 2.** Classical enzyme engineering strategies. Schematic comparison of three classical enzyme engineering strategies. (A) Rational design: targeted site-directed mutagenesis guided by structural and mechanistic knowledge of the active site. (B) Directed evolution: iterative cycles of random mutagenesis and high-throughput screening to accumulate beneficial mutations. (C) Semirational hotspot mutagenesis: focused combinatorial libraries at computationally predicted key positions, balancing screening efficiency with sequence diversity. Created with BioRender.com. → `figures/fig-2.md`

#### 2.1. Rational Design Based on Structural and Mechanistic Knowledge

Rational design is one of the first scientific strategies for engineering enzymes, and it relies on comprehensive information regarding structure, catalytic mechanisms, and substrate−protein interactions. Through experimental structural techniques such as X-ray crystallography, NMR spectroscopy, and, more recently, cryo-electron microscopy, it is possible to identify key amino acid residues involved in substrate binding, catalysis, and the structural stability of proteins.69,70 Site-directed mutagenesis may then be used for introducing mutations of amino acid residues predicted for improved function.36 A comprehensive comparison of these enzyme engineering strategies, including their principles, advantages, and limitations, is provided in Table 1. The limitations of each classical strategy directly motivated the development of specific data-driven and AI-based approaches: the mechanistic opacity of directed evolution motivated ML-guided fitness landscape modeling; the structural data requirements of rational design motivated AlphaFold-enabled structure prediction; and the experimental bottleneck of both approaches motivated DBTL automation.71 The closed-loop DBTL framework, discussed in detail in section 3.5, represents the conceptual and practical bridge between classical and AI-assisted enzyme engineering, making the transition operational rather than merely conceptual.

One of the key advantages of the rational design is its high level of precision. Rather than generating large numbers of new protein variants, this approach targets specific sites to enhance the enzyme activity. For instance, specific changes in active-site residues can improve enzyme activity or substrate specificity, while changes in surface residues can improve solubility or stability against denaturation.80,81 Rational design has proven effective, particularly in enhancing enzyme thermostability through the optimization of interactions, including hydrogen bonding, salt bridges, and hydrophobic interactions.82,83

It is true that while rational protein engineering has several advantages, it still faces certain limitations, as well. As the design of enzymes through rational techniques reveals, their functioning not only depends upon their structure but also upon their flexibility. There are many instances where mutations introduced into the enzyme structure at computationally favorable sites have resulted in a decrease in activity or instability of enzymes due to conformational changes in enzyme structure, disturbances in the electrostatic network, or epistatic effects on distantly located amino acid residues.84−86 The importance of enzyme flexibility in terms of enzyme activity suggests that some favorable mutations in enzyme function through rational techniques may remain unidentified. Consequently, it has been observed that rational enzyme design techniques may occasionally overlook advantageous mutations that exist outside the enzymes’ active sites.87,88

#### 2.2. Directed Evolution and Random Mutagenesis

Directed evolution has introduced a new realm in enzyme engineering by employing an innovative strategy inspired by the principles of natural selection. This technique, unlike conventional rational approaches, relies entirely on the generation of enzyme libraries through the randomization and/or recombination of the corresponding DNA, followed by iterative rounds of screening or selection.89,90 Additionally, techniques such as random mutagenesis use error-prone PCR <!-- page 5 continues this paragraph | read_via: text-layer --> to introduce mutations throughout the enzyme’s structure. DNA shuffling generates a greater variety of enzymes by combining multiple desirable mutations into a single nucleic acid sequence. After each mutagenesis cycle, automated testing systems are used to screen the activity, stability, and desired characteristics of the enzymes. The clones that are overexpressed and possess desirable characteristics are used as templates and are then subjected to cycles of mutagenesis, thereby accumulating desirable mutations.91,92

<!-- page 4 | read_via: text-layer -->

> **Table 1.** Comparison of Enzyme Engineering Strategies → `tables/table-1.md` (the whole page is this table, printed rotated 90°)

<!-- page 5 | read_via: text-layer -->

Directed evolution has successfully been employed to engineer enzymes with improved thermostability, altered substrate specificity, higher catalytic efficiency, and tolerance against aggressive industrial conditions.93 Among its advantages, one outstanding feature is the ability to explore large regions of sequence space, guided by very limited structural information. Often, directed evolution discovers unexpected mutations that give rise to their beneficial effects by mechanisms like improved kinetics of folding, enhanced conformational flexibility, or optimized dynamics of proteins.94−97

However, directed evolution often demands great resources due to the generally necessary extensive library construction and high-throughput screening. The outcome of this approach heavily depends on the availability of robust assays capable of pointing out improved variants at a rapid rate.54,95 Despite these challenges, directed evolution remains a cornerstone of classical enzyme engineering and is widely used today in both academic research and industrial enzyme development. The efficiency per round of evolution is often low (typically 0.1−1% of beneficial mutations per round), requiring multiple iterations.

#### 2.3. Semirational Engineering Approaches

Semirational engineering is an emergent design paradigm that integrates the precision of rational design with the combinatorial capacity of directed evolution.98,99 Unlike traditional approaches that indiscriminately change the sequence of an enzyme, semirational engineering targets areas or positions within an enzyme that are likely to affect its activity based on analysis of the enzyme’s three-dimensional structure, its similarity with other enzymes, or through computational approaches.100−102

One of the most common types of semirational strategies is saturation mutagenesis at specific positions of interest within the active site or substrate-binding pocket of proteins. Indeed, by systematically screening all possible amino acids at specific residues within the active or substrate-binding sites of proteins, it is possible to generate a wide variety of functional variants while keeping the library size manageable. Consensus sequence is another semirational strategy that makes use of homologous proteins to identify mutations that result in stability or activity.103 The main advantage of semirational engineering is improved efficiency.104,105 By restricting mutational screening to the functionally significant region of the protein sequence, it is possible to reduce the experimental burden while increasing the likelihood of identifying beneficial mutations. This strategy has been employed for improving phosphate liberation in the application of phytases in animal feed and for improving enantioselectivity in the synthesis of flavor esters using lipases.106,107 The major benefit associated with semirational design is that of enhanced efficiency, since limiting the search for mutations to biologically relevant sequences allows experiments to be more focused and effective.108,109

#### 2.4. Advances in Experimental Tools Supporting Classical Engineering

The efficiency of the classical strategies of enzyme engineering has been considerably improved with the advent of molecular biology and protein-expression technology. Synthetic gene synthesis, modular cloning strategies, and robotic DNA assembly approaches allow the rapid construction of mutant libraries.110 Progress in expression systems, including bacterial, yeast, and cell-free systems, also facilitates the rapid and efficient construction of mutant enzymes.111−117118

A further important contribution of high-throughput technology is to facilitate the classical engineering methods. Enzymes can be assessed in parallel using various microplates, fluorescence reporter systems, and automated liquid-handling systems.119,120 All of these developments have resulted in a faster rate of the “design−build−test” iterative cycle associated with “classical enzyme engineering.”

#### 2.5. Impact and Limitations of Classical Strategies

Classical enzymatic engineering methods have been successful in developing a range of industrially important enzymes. These methods have made significant contributions to the development and growth of the field of biotechnology.121 Improved hydrolases for food processing,122−125 oxidoreductases for pharmaceutical synthesis, and enzymes for waste degradation include enzymes developed using classical enzymatic engineering methods. These enzymes have proven to be versatile and effective.24,126−133

Nonetheless, there are specific limitations to classical approaches. For instance, classical approaches require substantial time and resources to execute the screening processes. Moreover, it becomes challenging to determine the intricate associations between the sequences and functions. With the sophistication of enzyme engineering problems, such as the design of entirely new catalytic activities or even the optimization of multiple enzyme pathways,134−137 the need for computational tools and AI-based methodologies using ML approaches becomes necessary. Therefore, the classical approaches have started to integrate ML and structural prediction approaches to form a hybrid approach.58,138

In summary, classical enzyme engineering approaches have established the conceptual and methodological platform for modern protein engineering techniques. Rational design, directed evolution, and the semirational approach, each of which has its own advantages, are of paramount and continued importance in the development of better biocatalysts.36,139,140 Knowledge of the classical approaches is, in fact, vital for understanding how this field has evolved and how conventional techniques can be linked with new ones, including those based on computer and artificial intelligence technologies, as described in the subsequent parts of this Review.

### 3. TRANSITION TO DATA-DRIVEN ENZYME ENGINEERING

Enzyme engineering used to be treated as an empirical science until the explosion of biological data availability, as well as computing power.141,142 It is true that conventional approaches to rational protein design and directed evolution have generated extensive experimental data for enzymes. However, over time, the availability of these data sets, together with improvements in sequencing technologies, structural biology tools, and bioinformatics, has opened up tremendous opportunities to reveal previously hidden links between protein <!-- page 6 continues this paragraph | read_via: text-layer --> sequences and functions. This explicitly shifts bioinformatics and omics data from purely experimental to computational enzyme engineering.143 Among many uses, data-driven approaches have been employed to estimate enzyme EC number, catalytic site, ideal operating conditions, substrate promiscuity, solubility, reaction selectivity, specificity, turnover number, and reaction route.144,145 It is worth noting that integrating computational models and statistical learning has enabled the development of rational, predictable, and highly efficient strategies for enzyme design. The integration of biological data sets, high-throughput screening, and machine learning models into a unified workflow is depicted in Figure 3, which focuses specifically on the data acquisition and model-training pipeline. This figure is distinct from Figure 6 (Section 4.3), which illustrates the fully automated, AI-driven closed-loop DBTL system for iterative enzyme optimization. The integration of biological data sets, high-throughput screening, and machine learning models into a unified workflow is depicted in Figure 3.

<!-- page 6 | read_via: text-layer -->

> **Figure 3.** Data-driven enzyme engineering pipeline. Workflow integrating biological data sets, deep mutational scanning, structural analysis, and machine learning to predict functional variants and accelerate enzyme optimization. Created with BioRender.com. → `figures/fig-3.md`

#### 3.1. Growth of Biological Data and High-Throughput Technologies

The shift to data-driven enzyme design has been enabled by an exponential rise in biological data. Large data sets of protein sequences have been created through high-throughput genome sequencing, dramatically reducing the time and effort required for scaling and avoiding repetitive tasks.146,147 Thousands of enzyme structures have been determined experimentally and by prediction and are now included in the structural databases. These databases have provided in-depth information on enzyme chemistry and protein structures. At the same time, high-throughput screening technologies, including microfluidics, automated liquid-handling tools, and next-generation phenotyping, have created unique opportunities to rapidly test large libraries of enzyme variants, thereby exponentially increasing the rate at which biological data are generated.148,149

Thus, the growth of sequencing databases has been remarkable. For instance, recent developments in protein structure prediction, such as AlphaFold3, which extends structural prediction beyond single protein monomers to multimolecular complexes, and ESMFold, have enabled the expansion of large-scale data sets with atomic-level precision across protein families.150,151

These technological advancements have enabled enzyme engineering workflows that focus on systematic data generation and analysis. For instance, deep mutational scanning studies examine the functional impact of mutations across many thousands of positions, creating comprehensive landscapes that define how mutations affect enzyme function.152 Deep mutational scanning (DMS), on the other hand, has emerged as a crucial technique for delineating protein fitness landscapes by systematically assessing the impact of mutations on enzyme performance, stability, and expression.144 These data are useful for training machine learning models and identifying patterns that may not be readily apparent in conventional experiments. Large biological data sets and high-throughput experimental methods have since come together to create the basis for data-driven enzyme engineering, enabling computational approaches to uncover patterns linking enzyme sequence, structure, and function. Deep mutational scanning (DMS) has emerged as a crucial technique for delineating protein fitness landscapes, systematically assessing the impact of thousands of mutations on enzyme performance, stability, and expression. These data are useful for training machine learning models and identifying patterns not readily apparent in conventional experiments.153,154

#### 3.2. Emergence of Bioinformatics and Computational Modeling

In silico bioinformatic approaches have enabled large-scale biological data sets to be analyzed and interpreted, thereby playing a critical role in the transition toward data-driven enzyme engineering. These techniques, especially directed evolution, have resulted in substantial progress in the enzyme design. Enzyme substrate specificity and thermostability have improved as a result of these innovations. Initial computational methods concentrated on examining sequence alignment algorithms and phylogenetic analysis to identify conserved residues and evolutionary relationships among homologous enzymes, thereby pointing to functional regions and structural constraints.155 Structural modeling techniques, including homology modeling and molecular docking, enable the prediction of enzyme−substrate interactions and assessment of the putative effects of specific mutations.156−160

Computational modeling methods such as molecular dynamics (MD) simulations and quantum mechanics have further expanded the possibilities for exploring enzyme behavior at atomic resolution.161 These simulations model protein flexibility and conformational changes over time, thereby imparting a dynamic quality to understanding catalytic reactions and their dependence on mutations.142,162−164

Computational tools for evaluating energy changes and conducting mutational scans of many potential mutations facilitate screening and subsequent prioritization of mutations for further testing. Overall, these tools have improved the efficiency of enzyme design by narrowing the space of potential site mutations.

<!-- page 7 | read_via: text-layer -->

Notwithstanding these advancements, conventional computational methods often require substantial computational resources and may inadequately capture intricate sequence−structure−function interactions. This constraint has spurred the development of machine learning methods capable of deriving patterns directly from large-scale biological data sets.

#### 3.3. Machine Learning and Predictive Modeling in Enzyme Engineering

The use of machine learning (ML) represents a crucial advancement toward a more data-centric methodology in enzyme engineering, thanks to the growing availability of annotated data. The advent of extensive data sets, such as the ESM Metagenomic Atlas and ProteinGym, coupled with automated machine learning-driven annotations, enables us to evaluate our hypothesis using significantly larger sample sizes.138 Researchers now use predictive models to formulate intricate predictions about the interrelations among enzyme sequences, structures, and activities and employ supervised learning models such as random forests, support vector machines, and neural networks to predict enzyme stability, catalytic efficiency, substrate specificity, and expression levels.165

Machine learning-guided enzyme research is at an exciting stage because ML tools have been highly successful in protein structure prediction and protein design. ML is adept at handling nonlinear relationships among residues that may otherwise go undetected by conventional methods. Additionally, predictive models may focus on beneficial mutations that are more likely to succeed, thereby reducing the number of iterations needed to achieve the desired outcome.166 Active learning methods, which guide algorithms to iteratively predict new experiments based on past results, have also been incorporated to enhance optimization and improve model precision.167 The amalgamation of computational biology and enzyme engineering could yield a universally applicable, cost-effective ML-guided directed evolution (MLDE) process for biocatalysis researchers in their routine investigations. However, a challenge in ML is the transferability and generalization of models.58 Machine learning models are frequently trained on data derived from a single protein family under specific substrates and reaction conditions, which may not be broadly applicable across different contexts. The wide variety of enzyme mechanisms, reactions, and experimental conditions pose a significant challenge for the application of machine learning in biocatalyst design, owing to the stringent quality control required for data collection and reporting, the complexities in standardizing data formats, the absence of substantial homogeneous data sets for model training, and the sluggish pace of new data acquisition for model testing. These difficulties may be resolved through transfer learning, in which models developed in one domain are refined using smaller, more pertinent data sets for a new application.

There are some fundamental problems with the data sets that prevent efficient training of the machine learning models for all use cases. In particular, most data sets of fitness scores that can be found in public sources are mostly concentrated on enzyme classes with many model representatives such as β-lactamases, fluorescent proteins, lipases, etc. Fitness is usually estimated using experimental data acquired under nonstandard conditions, thus preventing their intercomparison. In addition, kinetic constants kcat and KM as well as Tm and T50 parameters used to assess the stability of an enzyme differ significantly even when assessed via different protocols.168−170

#### 3.4. Integration of Structural Prediction and Deep Learning Technologies

The structural prediction of enzymes by sequence analysis is a critical and rigorous endeavor in computational biology.171 Early research made progress in protein structure prediction by extending deep learning-based methods. Recent breakthroughs in deep learning−based protein structure prediction have dramatically enhanced the accuracy and accessibility of structural information, such that at the end of 2019, David Baker’s team upgraded Rosetta and launched the trRosetta technique. This method combines the capabilities and advances of deep learning and Rosetta, enabling high-accuracy estimates on local computers and significantly reducing the barriers to protein structure prediction studies.172 High-precision models now enable reliable structural predictions even in the absence of experimental crystallographic data. These advances make structure-guided enzyme engineering possible at a scale previously unattainable and enable exploration of protein conformational landscapes with unprecedented detail.

Deep learning models, including protein language models trained on millions of sequences, can recognize and comprehend the distinct evolutionary and biochemical constraints encoded within protein families.60,173 These models can generate novel protein sequences with specific functions, make different predictions about mutations, and discover new functional motifs. Many research investigations at the 13th Community-Wide Experiment on the Critical Assessment of Techniques for Protein Structure Prediction (CASP13) structure prediction challenge174 demonstrated that employing deep learning techniques for protein structure prediction enables the generation of fold-level accurate models for proteins without homologues in the Protein Data Bank (PDB) directly from multiple sequence alignments (MSAs).175,176 Specifically, the original AlphaFold (2018), developed by DeepMind177 and Xu using RaptorX,176 demonstrated that distances between residues, rather than only the presence or absence of a contact, could be precisely predicted using deep learning on residue coevolution data; this early model was limited to single-chain distance-map prediction and lacked the end-to-end atomic-coordinate accuracy later achieved by AlphaFold2 and the multimolecular complex modeling capability introduced by AlphaFold3. Concurrently, researchers at MIT devised a diffusion model called FrameDiff, which is a generative deep learning model proficient at producing unprecedented protein architectures not found in nature. This model could produce protein backbone sequences of up to 500 amino acids without pretraining, hence enhancing the potential for rapid generation of longer structures and addressing the constraints of existing structure prediction algorithms.178 The integration of diverse structural models with generative AI has opened new avenues for the design of novel enzymes and their active sites.

#### 3.5. Closed-Loop Design−Build−Test−Learn Frameworks

The most significant achievements in data-driven enzyme engineering include the development of closed-loop design−build−test−learn (DBTL) workflows that progressively improve protein functionality by methodically refining designs based on experimental input.179 Thus, the DBTL cycle is an iterative process in which designs are executed, empirically <!-- page 8 continues this paragraph | read_via: text-layer --> evaluated, and refined on the basis of the outcomes. Each phase provides opportunities for technical advancement, yielding improvements in the efficiency, precision, and overall throughput throughout the cycle. In a DBTL cycle, computational prediction models are expected to generate enzyme variants based on the predicted target enzyme metrics. Subsequent testing and validation of these variants by automated systems will be conducted by using data-driven high-throughput assays. The data were thereafter incorporated into machine-based learning algorithms. To attain a diverse pool, various methodologies are typically employed, including rational and semirational design, evolutionary elucidation, and partial or complete randomization of the sequence.180

<!-- page 8 | read_via: text-layer -->

> **Figure 4.** Artificial intelligence models in enzyme engineering. Overview of computational architectures used for predicting enzyme structure, stability, and catalytic performance. (A) Classical machine learning models (random forests, support vector machines, gradient boosting) for sequence−function correlation and property prediction. (B) Deep neural networks (CNNs, RNNs/LSTMs) for capturing nonlinear sequence patterns in protein sequences and structures. (C) Protein language models (transformer-based architectures) using attention mechanisms and embeddings to capture evolutionary and functional signals from large-scale sequence data. (D) Graph neural networks (GNNs) modeling protein residue interaction graphs for active-site structure prediction, allosteric modulation analysis, and ligand binding inference. Created with BioRender.com. → `figures/fig-4.md`

The repeated integration of in silico and experimental methods accelerates enzyme optimization while reducing the resource consumption. DBTL frameworks further enable the exploration of large combinatorial mutation spaces that would be beyond human capability to experimentally scan. For instance, the SAMPLE181 platform significantly enhanced the thermostability of the glycoside hydrolase enzyme through Gaussian-process-driven autonomous agents that devised and executed experiments across 20 iterations while investigating less than 2% of the sequence space. The platform incorporated cloud-based laboratory automation with Gaussian decision making, showcasing autonomous DBTL cycles. In the same vein, the BO-EVO system182 combined robotic experimentation with Bayesian optimization to engineer the RhlA enzyme, resulting in a 4.8-fold increase in its specificity for rhamnolipid congener biosynthesis while examining only 1% of the potential variants. As automation technologies continue to improve, data-driven enzyme engineering is increasingly moving toward autonomous laboratories capable of continuous optimization and real-time decision making, thereby minimizing the necessity for manual work while augmenting precision, reproducibility, and throughput. The DBTL paradigm thus stands out as the major link between conventional empirical approaches to enzyme engineering and the current AI-aided methods. The closed-loop nature of the DBTL process ensures that the design and performance of proteins improve through iterative refinement, guided by experimental data.

### 4. AI-DRIVEN BIOCATALYST DESIGN

The introduction of AI technology has revolutionized the field of enzymatic design through the ability to explore new avenues not possible with traditional approaches. Four different AI-powered enzymatic design categories can be delineated based on differences in the requirements for data, difficulty of validation, maturity, and application in industry. The first design category of predictive mutation ranking is well-developed and used broadly, involving either supervised learning or zero-shot performance from large language models with 100−1000 labeled sequences and no structural information needed. Inverse folding and sequence design (such as ProteinMPNN) has been shown to produce structurally viable designs; however, experimental functional verification still needs to occur, and a known or computed target backbone structure is essential. Scaffold generation (such as RFdiffusion) represents the latest frontier with the ability to generate structural diversity, but catalytic activity design is currently difficult, given the high computational expense involved and the necessity of a precise definition of the desired catalytic geometry.76,183−185 A range of computational <!-- page 9 continues this paragraph | read_via: text-layer --> tools and techniques have been employed for AI-assisted design and engineering of food enzymes.186 Bayesian optimization-guided enzyme engineering of Candida antarctica lipase B has increased its enantioselectivity in ester flavor creation.187 Deep learning-guided engineering of pectinase enhanced catalytic performance in tobacco processing.188

<!-- page 9 | read_via: text-layer -->

> **Figure 5.** Generative AI for De Novo enzyme design. Computational pipeline for designing novel enzymes using generative models, structure prediction, energy filtering, and experimental validation to create new catalytic proteins. Created with BioRender.com. → `figures/fig-5.md`

Artificial intelligence has been increasingly employed to aid lipase production and engineering, enabling significant improvements in enzymatic performance.189

Artificial intelligence (AI), now a paradigm shift in enzyme development and design, offers the prospect of exploring and optimizing the vast spaces in enzyme sequences, structures, and functions, which were hitherto not tractable through conventional approaches.36,58,190 Machine learning and deep learning strategies rely on the application of protein sequences, structures, and evolutionary data to infer mutation outcomes and predict what is most beneficial for discovery and design. Rational design is performed through the application of molecular modeling and learning strategies. Generative AI modeling approaches, comprising variational autoencoders (VAEs), generative adversarial networks (GANs), and diffusion models, are used in enzyme design and development.60,71,191 They offer the advantage of predicting new sequences of enzymes with stable structures and specific activities across a variety of substrates by accurately predicting their structures. Synthetic biology approaches have the advantage of being integrated with AI-assisted enzyme development for the optimization of pathways in microbes.192,193 In conclusion, AI is a paradigm shift in the enzyme development and design. This approach offers the advantages of prediction and innovation in enzyme design. The integration of the two offers the advantage of optimizing the enzyme activity throughout the cell.

#### 4.1. Machine Learning and Deep Learning Approaches

Artificial intelligence has transformed enzyme engineering, enabling approaches previously not possible with traditional experimental methods.194,195 While traditional directed evolution methods follow a trial-and-error approach, machine learning models leverage diverse relationships among protein sequences, structures, and functions, drawing on knowledge from biochemistry, structure, and evolution to predict the functional outcomes. Machine learning models incorporate various aspects of sequence, physicochemical properties, structure, and evolution to identify beneficial mutations, minimize library sizes, and improve cycle numbers for efficient improvements.196,197 The major computational architectures and their roles in enzyme property predictions are summarized in Figure 4.

The supervised learning techniques include random forests, gradient boosting machines, Bayesian regression models, and support vector machines that have proven to be very strong in modeling the correlation between mutational properties and catalytic efficiency, substrate specificity, enantioselectivity, and thermostability.138,198,199 Semisupervised learning and transfer learning techniques, by using pretrained protein language models or structural embeddings, make it easier to gain knowledge from small-scale experimental data sets.200,201

Importantly, probabilistic machine learning models enable the quantification of uncertainty and help researchers to focus on variants with the highest expected information gain during experimental validation.202,203

The architectures of deep learning models have increased the predictive capacity of learning nonlinear relationships and complex interactions in protein sequences and three-dimensional structures.204,205 For structural contact maps and spatial protein structures, convolutional neural networks (CNNs) are used.206 Additionally, for sequential relationships important in protein folding and catalytic sites, recurrent neural networks (RNNs) and long short-term memory networks (LSTMs) are used.207,208 On the other hand, the use of graph neural networks (GNNs), in which proteins are modeled as a graph of interactome residues, is used for the prediction of the structure of the active site and the investigation of allosteric modulation and ligand binding interactions.209,210 The protein language models (PLMs) depend on the transformer architecture and have learned evolutionary signals from large amounts of protein sequence data, which predict mutational fitness in a zero-shot manner.183,211

AI model architectures have different optimization capabilities based on the certain metrics. In terms of predicting and optimizing stability, supervised regression models (RF and GB models), trained on melting temperature data, work well in cases involving single point mutations; ESM-1v zero-shot PLM scores correlate with stability modifications in different protein families; RoseTTAFold-structural embeddings work best in more complicated structural stability situations.183,212−214 In terms of substrate selectivity/specificity optimization, GNNs that represent graphs with nodes corresponding to proteins or ligands and edges corresponding to protein−ligand interactions <!-- page 10 continues this paragraph | read_via: text-layer --> work best for docking optimization and substrate optimization.215,216

<!-- page 10 | read_via: text-layer -->

> **Figure 6.** AI-driven closed-loop DBTL system. Circular design−build−test−learn framework integrating artificial intelligence, robotic automation, microbial expression, and high-throughput screening for iterative optimization of engineered enzymes. Created with BioRender.com. → `figures/fig-6.md`

The increased accessibility of using molecular dynamics simulations, docking studies, and quantum mechanics/molecular mechanics through the workflow process of AI has improved the interpretation of calculated mutations using mechanistic interpretations.217,218 The hybrid model enables the search for transition-state stability methods, the optimization of electrostatic network systems, and the conformational dynamics analysis. The active learning method enables efficient optimization with these tools through iterative processes that leverage new experimental results to adaptively optimize the protein libraries. The optimization process significantly reduces experimental costs and enables fast screening to find highly optimized catalysts.36,40

#### 4.2. De Novo Enzyme Design and Protein Generation

The advent of generative artificial intelligence has allowed for a paradigm shift, or change in paradigm, from optimizing known enzymes to designing new proteins that are of specific catalytic activity.56,219 This has allowed for advancements utilizing deep generative models, variational autoencoders, generative adversarial networks, autoregressive sequence models, and protein design diffusion models to create new synthetic protein sequences that are computationally predicted to form stable three-dimensional structures, while also meeting specific predefined constraints.220,221 This has allowed researchers to explore uncharted regions of protein sequence space, or the so-called “dark protein space,” and to discover new protein functions that are not part of any natural evolutionary route. The overall pipeline for generative AI-driven enzyme design, including sequence generation, structural validation, and experimental screening, is illustrated in Figure 5.

The process of de novo enzyme design using the RFdiffusion-ProteinMPNN-AlphaFold pipeline is done in the following steps. (1) The first step involves the creation of a protein backbone scaffold using RFdiffusion, which incorporates the desired catalytic residue at the required geometry, employing diffusion modeling trained on RoseTTAFold. (2) The next step is the use of ProteinMPNN to perform inverse folding that designs the amino acid sequence for adopting the backbone scaffold while maximizing the thermodynamic stability through the usage of graph neural networks on protein backbone coordinates. (3) AlphaFold2 (or AlphaFold3 for protein−ligand complex) validates the designed sequence through validation by pLDDT score and RMSD from RFdiffusion targets.76,185,222,223

Highly accurate structure prediction software packages, such as AlphaFold2 and RoseTTAFold, facilitate rapid structural verification of AI-designed sequences, enabling screening for correct folding, the topological orientation of active sites, and the structure of substrate-binding pockets before laboratory synthesis.58 For instance, structure-dependent generative models can be employed to engineer enzymes tuned to specific transition states or reaction intermediates, which bring together catalytic sites, proton relays, and substrate tunnels that are kinetically optimal.224,225

Today, de novo design technologies emphasize the importance of active-site engineering through scaffold design, loop optimization, and pocket engineering to achieve a desired catalytic property.226,227 AI-designed enzymes have demonstrated the ability to catalyze reactions not found in nature, such as carbon−silicon bond formation, stereoselective carbon−carbon couplings, and novel oxidative reactions. Furthermore, generative models can be engineered to meet specific requirements for industrial processes such as solvent tolerance, high pH stability, and proteolytic stability. Such tools, which combine generative models with rapid DNA synthesis and screening technologies, enable rapid experimental verification of thousands of designs.58

#### 4.3. Integration with Synthetic Biology

Unlike the data-driven pipeline in Figure 3, which emphasizes computational model construction, the AI-driven closed-loop DBTL framework depicted in Figure 6 represents the operational integration of AI with robotic automation, microbial expression systems, and high-throughput functional assays for real-time iterative optimization. The combined application of artificial intelligence-based enzyme engineering and synthetic biology can fully optimize metabolic pathways and synthetic cell systems, unlike that of individual enzyme optimization. In artificial cell systems and optimized microorganisms, <!-- page 12 continues this paragraph | read_via: text-layer --> enzyme optimization is affected by the cellular environment, metabolic flux distribution, and regulatory interactions.228−231 Furthermore, AI-based modeling of metabolic systems can be achieved through combining genome-scale modeling, constraint-based flux balance equations, and reinforcement learning algorithms.232,233

<!-- page 11 | read_via: text-layer -->

> **Table 2.** Artificial Intelligence Tools and Computational Approaches in Enzyme Engineeringᵃ → `tables/table-2.md` (the whole page is this table, printed rotated 90°; footnote ᵃ is in the table file)

<!-- page 12 | read_via: text-layer -->

The platforms used in synthetic biology include DNA assembly, the CRISPR/Cas system for genome editing, and transcriptional circuits to engineer AI-optimized enzymes within a microbial chassis. The machine learning models are also trained on multiomic data, including transcriptomic, proteomic, metabolomic, and fluxomic data sets, to understand the impact of metabolic burden, resource competition, and interactions between pathways.234,235

Advances in digital twin science leverage novel technologies that can mimic the environment of microbes. The simulation can predict metabolic behavior in response to nutrients, stress, or fermentation environments.236,237 The design-build-test-learn automation enables AI analysis that can improve engineered metabolisms.238 Artificial intelligence-assisted synthetic biology can optimize enzyme kinetics and physiology. Artificial intelligence-assisted synthetic biology can develop resilient metabolisms, scale yields, and convert synthesized biocatalysts into functional biocatalysts, such as pharmaceuticals, functional foods, or green chemistry.61,239−243 The integration of artificial intelligence with automated laboratory systems in iterative optimization cycles is shown in Figure 6.

Published evidence clearly shows that enzyme engineering by using the AI approach has already become an integral part of the pathway level synthetic biology approach: (1) ML-driven promoter engineering along with enzyme engineering has increased the production of lycopene and isobutanol in E. coli by allowing simultaneous optimization of gene expression and enzyme kinetics;244,245 (2) AI-driven flux balance analysis has aided in selecting enzyme candidates for enhanced production of fatty acids in Yarrowia lipolytica through choosing nonconventional enzyme candidates;246,247 and (3) multiomic data-driven optimization has led to improving the efficiency of amino acid biosynthesis pathways.248

### 5. CHALLENGES AND FUTURE PERSPECTIVES

Notwithstanding the significant advances in AI-assisted enzyme engineering, some important challenges remain. The first is the lack of quality experimental data that can be used for training predictive models, especially for noncommon reactions, harsh conditions, or non-natural substrates.58,186,249 Many current data sets are skewed toward common enzyme families, hindering machine learning models’ ability to make generalizable predictions. Additionally, the validation of AI-designed enzymes is still a challenge since the predictions made by the computer models have to be verified by experimental methods that involve synthesizing, expressing, and testing the enzymes’ activity.58,67 Key artificial intelligence tools and computational approaches currently used in enzyme engineering are summarized in Table 2, highlighting their applications and capabilities.

In the context of agricultural and food applications, there are some additional challenges for the sector to overcome. AI-designed enzymes used in food processing need to be compliant with the strict regulatory criteria, such as being generally recognized as safe (GRAS) or something similar, meaning that there needs to be considerable testing for toxicity and allergen potential, apart from standard characterization of enzyme catalytic properties.250 Enzymes used in food processing need to work under moderate temperature ranges (4−50 °C), moderate pH, and in the presence of food-related components, which may be inhibitors for enzymes. Specificity toward substrates in food matrices contrary to testing done with pure substrates in laboratories while the food matrices used for enzyme-assisted food processing contain highly heterogeneous substrates.251

To tackle these issues, there is a need for a very tight integration of computational and experimental approaches, such as DBTL cycles, high-throughput screening, and robotic synthesis.67,259 Establishing standardized, publicly available data sets and challenge problems could also enhance the reproducibility and accuracy of models. Collaboration between computational biologists, structural biochemists, synthetic biologists, and process engineers will be critical in implementing AI insights into biocatalytic applications.56,67

Looking ahead, sustainability is expected to come to the forefront as a key driver of enzyme engineering. Future biocatalysts are expected to facilitate carbon-neutral chemical synthesis, waste valorization, and environmentally sustainable industrial production.260−263 At the same time, issues related to ethics, law, and regulations are expected to become increasingly important as AI-assisted enzyme engineering gains momentum and more people gain access to highly effective biocatalysts.264 Thus, the challenges will bring AI-assisted enzyme engineering to the forefront as a core component of sustainable biotechnology and future industrial biocatalysis.58,249

To summarize, a significant paradigm shift has occurred in the area of enzyme engineering in recent years, that is, traditional knowledge-based methods have been replaced with current technology that integrates artificial intelligence into the enzyme engineering process. Although the rational design approach and directed evolution served as a basis for optimizing biocatalysts, AI, deep learning, and generative AI technologies are now changing the entire landscape of enzyme engineering at an accelerated speed with a great deal of accuracy. Artificial intelligence combined with high-throughput screening, modeling, and synthetic biology allows for the design of tailored enzymes with enhanced catalytic efficiency, novel substrate specificity, and increased stability in an industrial environment. The possible applications of such technologies in the future are tremendous when it comes to sustainable biotechnology and environmental friendliness.

### ■ AUTHOR INFORMATION

#### Corresponding Author

Yong Chen − School of Life Sciences, Jiangsu University, Zhenjiang, Jiangsu 212000, China; orcid.org/0000-0003-0202-1043; Email: yongchen@ujs.edu.cn

#### Authors

Mati Ullah − School of Life Sciences, Jiangsu University, Zhenjiang, Jiangsu 212000, China

Muhammad Rizwan − College of Fisheries, Huazhong Agriculture University, Wuhan 430070 Hubei,, China

Vivian Andoh − School of Life Sciences, Jiangsu University, Zhenjiang, Jiangsu 212000, China

Ali Raza − School of Life Sciences, University of Science and Technology of China, Hefei 230026 Anhui,, China

<!-- page 13 | read_via: text-layer -->

Muhammad Naeem − School of Life Sciences, Jiangsu University, Zhenjiang, Jiangsu 212000, China; orcid.org/0009-0002-2502-4482

Muhammad Ihtesham Waheed − Department of Plant Breeding and Genetics, University of Agriculture, Peshawar 25000 Khyber Pakhtunkhwa, Pakistan

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.jafc.6c04272

#### Author Contributions

M.U.: Writing original draft, formal analysis, and conceptualization. M.R., literature search and data analysis. M.I. Waheed: Literature search and data analysis. V.A. and M.N.: Overall improvement of the manuscript and grammatical correction. A.R.: Validation, software, and graphics. Y.C.: Conceptualization, review and editing, and supervision.

#### Funding

This study was financially supported by the High-level Talent Fund of Jiangsu University (Grant No. 5501330015) and the Open Project Funding of the Key Laboratory of Fermentation Engineering, Ministry of Education (Grant No. 202409FE01).

#### Notes

The authors declare no competing financial interest.

### ■ ACKNOWLEDGMENTS

The Authors are thankful to Jiangsu University for financially supporting this study through the High-level Talent Fund of Jiangsu University (Grant No. 5501330015).

### ■ REFERENCES

(1) Wang, K. Y.; Zhang, J.; Hsu, Y. C.; Lin, H.; Han, Z.; Pang, J.; Yang, Z.; Liang, R. R.; Shi, W.; Zhou, H. C. Bioinspired framework catalysts: from enzyme immobilization to biomimetic catalysis. Chem. Rev. 2023, 123 (9), 5347−5420.

(2) Huang, W. Application of synthetic biology in directed evolution to enhance enzyme catalytic efficiency Biological Evidence 2024; Vol. 14, DOI: 10.5376/be.2024.14.0015.

(3) Zhao, L.; Wang, Y.; Wang, Y.; Li, B.; Gu, X.; Zhang, X.; Boateng, N. A. S.; Zhang, H. Effect of β-glucan on the biocontrol efficacy of Cryptococcus podzolicus against postharvest decay of pears and the possible mechanisms involved. Postharvest Biol. Technol. 2020, 160, No. 111057.

(4) Guo, S.; Abiso Godana, E.; Yang, Q.; Wang, K.; Chen, H.; Zhang, H. Culturing of Wickerhamomyces anomalus together with chitosan improves its oxidative stress tolerance and disease defence-related enzymes. New Zealand J. Crop Horticultural Sci. 2025, 53 (3), 549−562.

(5) W Guo, S.; Abiso Godana, E.; Yang, Q.; Wang, K.; Chen, H.; Zhang, H. Culturing of Wickerhamomyces anomalus together with chitosan improves its oxidative stress tolerance and disease defence-related enzymes. New Zealand J. Crop Horticultural Sci. 2019, 99 (7), 3291−3298.

(6) Jiaojiao, X.; Bin, Z.; Ruoyu, Z.; Onyinye, A. I. Lipase nanogel catalyzed synthesis of vitamin E succinate in non-aqueous phase. J. Sci. Food Agric. 2021, 101 (8), 3186−3192.

(7) Thakur, N.; Bhalla, T. C.Enzymes and their significance in the industrial bioprocesses. In Basic Biotechniques for Bioprocess and Bioentrepreneurship, 2023; pp 273−284.

(8) Thatoi, H.; Mohapatra, S.; Das, S. K.eds., 2021. Bioprospecting of Enzymes in Industry, Healthcare and Sustainable Environment. Singapore, 2021.

(9) Cheng, Y.; Donkor, P. O.; Ren, X.; Wu, J.; Agyemang, K.; Ayim, I.; Ma, H. Effect of ultrasound pretreatment with mono-frequency and simultaneous dual frequency on the mechanical properties and microstructure of whey protein emulsion gels. Food Hydrocolloids 2019, 89, 434−442.

(10) Zhang, Z.; Wang, Y.; Dai, C.; He, R.; Ma, H. Alkali extraction of rice residue protein isolates: Effects of alkali treatment conditions on lysinoalanine formation and structural characterization of lysinoalanine-containing protein. Food Chem. 2019, 289, 609−615.

(11) Wen, C.; Zhang, J.; Zhang, H.; Duan, Y.; Ma, H. Effects of divergent ultrasound pretreatment on the structure of watermelon seed protein and the antioxidant activity of its hydrolysates. Food Chem. 2019, 299, No. 125165.

(12) Gao, X.; Zhang, J.; Liu, E.; Yang, M.; Chen, S.; Hu, F.; Ma, H.; Liu, Z.; Yu, X. Enhancing the taste of raw soy sauce using low intensity ultrasound treatment during moromi fermentation. Food Chem. 2019, 298, No. 124928.

(13) Gao, X.; Liu, E.; Zhang, J.; Yang, M.; Chen, S.; Liu, Z.; Ma, H.; Hu, F. Effects of sonication during moromi fermentation on antioxidant activities of compounds in raw soy sauce. LWT 2019, 116, No. 108605.

(14) Gao, X.; Yin, Y.; Yan, J.; Zhang, J.; Ma, H.; Zhou, C. Separation, biochemical characterization and salt-tolerant mechanisms of alkaline protease from Aspergillus oryzae. J. Sci. Food Agric. 2019, 99 (7), 3359−3366.

(15) Wang, F.; Xu, H.; Wang, M.; Yu, X.; Cui, Y.; Xu, L.; Ma, A.; Ding, Z.; Huo, S.; Zou, B.; Qian, J. Application of immobilized enzymes in juice clarification. Foods 2023, 12 (23), 4258.

(16) Wang, H.; Qi, X.; Gao, S.; Kan, G.; Damdindorj, L.; An, Y.; Lu, F. Characterization of a novel multifunctional β-glucosidase/xylanase/feruloyl esterase and its effects on improving the quality of Longjing tea. Food Chem. 2024, 453, No. 139637.

(17) Wang, F.; Wang, M.; Xu, L.; Qian, J.; Xu, B.; Gao, X.; Ding, Z.; Cui, K. Application and possible mechanism of microbial fermentation and enzyme catalysis in regulation of food flavour. Foods 2025, 14 (11), 1909.

(18) Gao, S.; Sun, Q.; Katona, J.; Zhang, D.; Zhang, Y.; Zou, X. Recent advances in metal−organic framework nanozyme (MOFzyme)-based biosensors for detecting food contaminants. J. Agric. Food Chem. 2025, 73 (37), 23045−23077.

(19) Aregbe, A. Y.; Murtaza, S.; Falade, E. O.; Rahman, M. H.; Ma, Y. Synergistic Effect of Enzyme-Assisted Fermentation on Phytochemical Content, Volatile Profile, and Antioxidant, Antidiabetic, and ACE Inhibitory Properties of Sea Buckthorn-Based Cereal Beverages. Food Science & Nutrition 2025, 13 (12), No. e71217.

(20) Han, E.; Bao, M.; Li, Y.; Dong, X.; Cai, J. Biomimetic enzyme electrochemical sensor based on nanocomposites of carbon black coated ZnO nanoflowers/poly (L-phenylalanine) for food colorant analysis. Food Bioscience 2025, No. 108098.

(21) Zhang, H.; Zhou, J.; Zheng, X.; Zhang, Z.; Wang, Z.; Tan, X. Characterization of a Desiccation Stress Induced Li pase Gene from Brassica napus L., 2018.

(22) Cheng, Z.; Wu, B.; Bai, J.; Fan, S.; Daglia, M.; Li, J.; Zhao, Y.; He, Y.; Zhu, L.; Xiao, X. Heterologous expression and enzymatic characteristics of sulfatase from Lactobacillus plantarum dy-1. Food Function 2024, 15 (10), 5439−5449.

(23) Zan, X.; Li, A.; Xu, Y.; Meng, Q.; Luo, T.; Sun, L.; Sun, W.; Cui, F. Lipases from bacteria and fungi: Classification, subcellular localization, and regulation of activity. J. Agric. Food Chem. 2025, 73 (27), 16697−16714.

(24) Farhan, M.; Hasani, I. W.; Khafaga, D. S.; Ragab, W. M.; Ahmed Kazi, R. N.; Aatif, M.; Muteeb, G.; Fahim, Y. A. Enzymes as catalysts in industrial biocatalysis: advances in engineering, applications, and sustainable integration. Catalysts 2025, 15 (9), 891.

(25) Wang, L.; Li, W.; Liu, Y.; Zhi, W.; Han, J.; Wang, Y.; Ni, L. Green separation of bromelain in food sample with high retention of enzyme activity using recyclable aqueous two-phase system containing a new synthesized thermo-responsive copolymer and salt. Food Chem. 2019, 282, 48−57.

(26) Musa, A.; Gasmalla, M. A.; Ma, H.; Sarpong, F.; Wali, A.; Awad, F. N.; Duan, Y. Effect of a multi-frequency counter-current S-type ultrasound pretreatment on the defatted corn germ protein: enzymatic hydrolysis, ACE inhibitory activity and structural characterization. Food & function 2019, 10 (9), 6020−6029.

<!-- page 14 | read_via: text-layer -->

(27) Boasiako, T. A.; Hua, F.; YuQing, X.; Boateng, I. D.; Ma, Y. Enzymatic catalytic dynamics of lactic-acetic acid co-fermentation: Effect of cellulase on the physicochemical, phytochemicals, volatiles, and antioxidant activity of jujube puree extracts. Ind. Crops Prod. 2024, 222, No. 119590.

(28) Xu, L.; Sethupathy, S.; Liang, Z.; Zhuang, Z.; Zhang, Y.; Sun, J.; Zhu, D. NAD+ regeneration-coupled enzymatic bioconversion of lignin-derived vanillin into vanillic acid: A cleaner production approach. Ind. Crops Prod. 2024, 222, No. 119921.

(29) Lu, C.; Zhang, J.; Zhao, X.; Zi, Y.; Xiao, X. Biotransformation of phenolic acids in foods: pathways, key enzymes, and technological applications. Foods 2025, 14 (13), 2187.

(30) Gao, R.; Shi, T.; Liu, X.; Zhao, M.; Cui, H.; Yuan, L. Purification and characterisation of a salt-stable protease from the halophilic archaeon Halogranum rubrum. J. Sci. Food Agric. 2017, 97 (5), 1412−1419.

(31) Xia, Y.; Zhao, J.; Saeed, M.; Hussain, N.; Chen, X.; Guo, Z.; Yong, Y.; Chen, H. Molecular modification strategies of nitrilase for its potential application in agriculture. J. Agric. Food Chem. 2024, 72 (27), 15106−15121.

(32) Yan, M.; Chen, Y.; Feng, Y.; Saeed, M.; Fang, Z.; Zhen, W.; Ni, Z.; Chen, H. Perspective on agricultural industrialization: modification strategies for enhancing the catalytic capacity of keratinase. J. Agric. Food Chem. 2024, 72 (24), 13537−13551.

(33) Geng, A.; Li, N.; Zayas-Garriga, A.; Xie, R.; Zhu, D.; Sun, J. Direct conversion of minimally pretreated corncob by enzyme-intensified microbial consortia. Agriculture 2024, 14 (9), 1610.

(34) Peng, Y.; Sun, Q.; Park, Y. Chicoric acid promotes glucose uptake and Akt phosphorylation via AMP-activated protein kinase α-dependent pathway. J. Functional Foods. 2019, 59, 8−15.

(35) Ming, L.; Zhou, Y.; Li, N.; Zhou, X.; Zhang, H.; Zou, X.; Zhang, C. Nanozyme-Amplified lateral flow Nanobody-immunoassay via PEI-mediated Coupling Strategy for Sensitive Detection of 3-Phenoxybenzoic Acid. Food Bioscience 2025, 73, No. 107611.

(36) Han, J.; Ullah, M.; Andoh, V.; Khan, M. N.; Feng, Y.; Guo, Z.; Chen, H. Engineering bacterial chitinases for industrial application: from protein engineering to bacterial strains mutation! A comprehensive review of physical, molecular, and computational approaches. J. Agric. Food Chem. 2024, 72 (42), 23082−23096.

(37) Shi, N.; Li, S.; He, L.; Feng, Y.; Saeed, M.; Ma, Y.; Ni, Z.; Zhu, D.; Chen, H. High-throughput screening and identification of lignin peroxidase based on spore surface display of Bacillus subtilis. J. Sci. Food Agriculture 2025, 105 (4), 2179−2189.

(38) Wu, Z.; Li, P.; Chen, Y.; Chen, X.; Feng, Y.; Guo, Z.; Zhu, D.; Yong, Y.; Chen, H. Rational design for enhancing cellobiose dehydrogenase activity and its synergistic role in straw degradation. J. Agric. Food Chem. 2024, 72 (44), 24620−24631.

(39) He, L.; Yan, M.; Naeem, M.; Chen, M.; Chen, Y.; Ni, Z.; Chen, H. Enhancing manganese peroxidase: innovations in genetic modification, screening processes, and sustainable agricultural applications. J. Agric. Food Chem. 2024, 72 (47), 26040−26056.

(40) Ullah, M.; Naeem, M.; Andoh, V.; Khan, M. N.; Han, J.; Rizwan, M.; Hussain, N.; Saeed, M.; Chen, Y.; Chen, H. Lactic acid bacteria as biofactories: Mechanistic insights, engineering strategies, and future horizons for heterologous enzyme expression. J. Agric. Food Chem. 2025, 73 (26), 16028−16048.

(41) Li, P.; Feng, Y.; Wu, Z.; Saeed, M.; Hu, C.; Zhu, D.; Chen, H. Advances in cellobiose dehydrogenases: molecular modifications and high-throughput screening for biotechnological applications. J. Agric. Food Chem. 2025, 73 (25), 15467−15479.

(42) Yan, M.; Wang, Z.; Zhou, H.; Chen, Y.; Saeed, M.; Xu, Y.; Chen, Y.; Ni, Z.; Fang, Z.; Chen, H. Exploring the potential of spore surface-displayed keratinase for feather waste degradation using high-throughput screening. J. Sci. Food Agric. 2025, 105 (11), 5714−5727.

(43) Gu, Y.; Jiang, M.; Qiao, X.; Wang, S.; Ju, X.; Li, L.; Chen, H.; Wei, D.; Chen, Z. Ancestral nitrilase mining and semi-rational engineering for enhanced thermal stability in rapeseed meals-derived nitriles degradation. J. Agric. Food Chem. 2025, 73 (2), 1505−1515.

(44) Chen, X.; Li, Z.; Wu, Z.; Feng, Y.; Chen, Y.; Ma, Y.; Guo, Z.; Chen, H. Spore display innovation technology for unlocking new substrates for glucose oxidase. J. Sci. Food Agric. 2025, 105 (13), 7112−7123.

(45) Ullah, M.; Xia, Y.; Alshaya, D. S.; Han, J.; Attia, K. A.; Shah, T. A.; Chen, H. Display of bacterial Exochitanase on Bacillus subtilis spores improved enzyme stability and recyclability. Molecules 2024, 29 (18), 4302.

(46) Leng, W.; Li, Y.; Liang, X.; Yuan, L.; Li, X.; Gao, R. Engineering of protein glutaminase for highly efficient modification of fish myofibrillar protein through structure-based and computational-aided strategy. Food Chem. 2024, 461, No. 140845.

(47) Wei, Y.; Luo, S.; Wei, X.; Chen, Z.; Dong, L.; Zhu, L.; Zhang, D.; Gao, H.; Qin, Z. Mutational Analysis and Application of a Multidomain GH157 Family Endo-β-1, 3-glucanase from Bacteroides sp. M27. J. Agric. Food Chem. 2025, 73 (28), 17855−17866.

(48) Osae, R.; Zhou, C.; Xu, B.; Tchabo, W.; Tahir, H. E.; Mustapha, A. T.; Ma, H. Effects of ultrasound, osmotic dehydration, and osmosonication pretreatments on bioactive compounds, chemical characterization, enzyme inactivation, color, and antioxidant activity of dried ginger slices. J. Food Biochem. 2019, 43 (5), No. e12832.

(49) Wang, Q.; Zabed, H. M.; Zhao, M.; Qi, X. A Deeper Insight into the Thermostability of a Novel Laccase Designed by Data-Driven Mining and Rational Engineering. J. Agric. Food Chem. 2025, 73 (37), 23498−23509.

(50) Chen, Y.; Li, M.; Chen, H.; Saeed, M.; Ni, Z.; Guo, Z.; Fang, Z.; Feng, Y. Directed evolution modification of the keratinase KerD21 and application in feather powder fermented feed. J. Sci. Food Agric. 2025, 105 (14), 8171−8185.

(51) Zan, X.; Cui, F.; Sun, J.; Zhou, S.; Song, Y. Novel dual-functional enzyme Lip10 catalyzes lipase and acyltransferase activities in the oleaginous fungus Mucor circinelloides. J. Agric. Food Chem. 2019, 67 (47), 13176−13184.

(52) Ravikumar, Y.; Arsalan, A.; Tang, X.; Zhang, G.; Qi, X. Enhanced Thermostability of an Improved l-Arabinose Isomerase Mutant for d-Tagatose Synthesis by Molecular Dynamics Simulations-Guided Rational Redesign of Flexible Regions. J. Agric. Food Chem. 2025, 73 (34), 21488−21503.

(53) Ndochinwa, O. G.; Wang, Q. Y.; Amadi, O. C.; Nwagu, T. N.; Nnamchi, C. I.; Okeke, E. S.; Moneke, A. N. Current status and emerging frontiers in enzyme engineering: An industrial perspective. Heliyon 2024, 10 (11), e32673 DOI: 10.1016/j.heliyon.2024.e32673.

(54) Liu, Z.; Chen, S.; Wu, J. Advances in ultrahigh-throughput screening technologies for protein evolution. Trends Biotechnol. 2023, 41 (9), 1168−1181.

(55) Bozkurt, E. U.; Ørsted, E. C.; Volke, D. C.; Nikel, P. I. Accelerating enzyme discovery and engineering with high-throughput screening. Nat. Prod. Rep. 2026, 43, 313 DOI: 10.1039/D4NP00031E.

(56) Markus, B.; C, G. C.; Andreas, K.; Arkadij, K.; Stefan, L.; Gustav, O.; Elina, S.; Radka, S. Accelerating biocatalysis discovery with machine learning: a paradigm shift in enzyme engineering, discovery, and design. ACS Catal. 2023, 13 (21), 14454−14469.

(57) Zhou, J.; Huang, M. Navigating the landscape of enzyme design: from molecular simulations to machine learning. Chem. Soc. Rev. 2024, 53 (16), 8202−8239.

(58) Khan, M. F.; Khan, M. T. AI-driven enzyme engineering: emerging models and next-generation biotechnological applications. Molecules 2026, 31 (1), 45.

(59) Hu, B.; Tan, C.; Wu, L.; Zheng, J.; Xia, J.; Gao, Z.; Liu, Z.; Wu, F.; Zhang, G.; Li, S. Z. Advances of deep learning in protein science: a comprehensive survey, 2024, arXiv:2403.05314. arXiv.org e-Print archive https://arxiv.org/abs/2403.05314.

(60) Wen, S.; Zheng, W.; Bornscheuer, U. T.; Wu, S. Generative artificial intelligence for enzyme design: Recent advances in models and applications. Curr. Opin. Green Sustainable Chem. 2025, 52, No. 101010.

<!-- page 15 | read_via: text-layer -->

(61) Artificial Intelligence and Biological Sciences; Mohanan, P. V., Ed.; CRC Press, Taylor & Francis Group, 2025.

(62) Zhou, Y.; Liu, Y.; Gao, F.; Xia, Z.; Zhang, Z.; Addai, F. P.; Zhu, Y.; Chen, J.; Lin, F.; Chen, D. β-Galactosidase: Insights into source variability, genetic engineering, immobilisation and diverse applications in food, industry and medicine. International Journal of Dairy Technology 2024, 77 (3), 651−679.

(63) Gao, S.; Zhang, Y.; Sun, Q.; Guo, Z.; Zhang, D.; Zou, X. Enzyme-assisted patulin detoxification: Recent applications and perspectives. Trends Food Sci. Technol. 2024, 146, No. 104383.

(64) Shouket, S.; khurshid, S.; Khan, J.; Khan, J.; Batool, R.; Batool, R.; Sarwar, A.; Sarwar, A.; Aziz, T.; Aziz, T.; Alhomrani, M.; Alhomrani, M.; Alamri, A. S.; Alamri, A. S.; Sameeh, M. Y.; Sameeh, M. Y.; Filimban, F. Z. Enhancement of shelf-life of food items via immobilized enzyme nanoparticles on varied supports. A sustainable approach towards food safety and sustainability. Food Res. Int. 2023, 169, No. 112940.

(65) Yang, R.; Liu, Z.; Chen, H.; Zhang, X.; Sun, Q.; El-Mesery, H. S.; Lu, W.; Dai, X.; Xu, R. Advances in nanozyme catalysis for food safety detection: A comprehensive review on progress and challenges. Foods 2025, 14 (15), 2580.

(66) Fang, S.; Huang, W.; Wu, J.; Han, J.; Wang, L.; Wang, Y. Separation and purification of recombinant β-glucosidase with hydrophobicity and thermally responsive property from cell lysis solution by foam separation and further purification. J. Agric. Food Chem. 2023, 71 (7), 3362−3372.

(67) Lateef Junaid, M. A. Artificial intelligence driven innovations in biochemistry: A review of emerging research frontiers. Biomolecules Biomedicine 2025, 25 (4), 739.

(68) Wu, Q.; Gu, J. Design and research of robot visual servo system based on artificial intelligence. Agro Food Industry Hi-Tech 2017, 28 (1), 125−128.

(69) García-Nafría, J.; Tate, C. G. Structure determination of GPCRs: cryo-EM compared with X-ray crystallography. Biochem. Soc. Trans. 2021, 49 (5), 2345−2355.

(70) Srivastava, A.; Nagai, T.; Srivastava, A.; Miyashita, O.; Tama, F. Role of computational methods in going beyond X-ray crystallography to explore protein structure and dynamics. Int. J. Molecular Sci. 2018, 19 (11), 3401.

(71) Shi, H.; Bai, X.; Tian, F.; Li, Y.; Li, D.; Yao, L.; Xue, C.; Tang, C. Artificial intelligence-driven enzyme engineering from structural prediction to de novo design. J. Agric. Food Chem. 2026, 74 (12), 9975−9990.

(72) Iyengar, R. 1993. Molecular and functional diversity of mammalian Gs-stimulated adenylyl cyclases. FASEB J. 1993, 7 (9), 768−775.

(73) Arnold, F. H. Directed evolution: bringing new chemistry to life. Angew. Chem. 2018, 57 (16), 4143.

(74) Chica, R. A.; Doucet, N.; Pelletier, J. N. Semi-rational approaches to engineering enzyme activity: combining the benefits of directed evolution and rational design. Curr. Opin. Biotechnol. 2005, 16 (4), 378−384.

(75) Röthlisberger, D.; Khersonsky, O.; Wollacott, A. M.; Jiang, L.; DeChancie, J.; Betker, J.; Gallaher, J. L.; Althoff, E. A.; Zanghellini, A.; Dym, O.; Albeck, S.; et al. Kemp elimination catalysts by computational enzyme design. Nature 2008, 453 (7192), 190−195.

(76) Watson, J. L.; Juergens, D.; Bennett, N. R.; Trippe, B. L.; Yim, J.; Eisenach, H. E.; Ahern, W.; Borst, A. J.; Ragotte, R. J.; Milles, L. F.; Wicky, B. I.; et al. De novo design of protein structure and function with RFdiffusion. Nature 2023, 620 (7976), 1089−1100.

(77) Yang, K. K.; Wu, Z.; Arnold, F. H. Machine-learning-guided directed evolution for protein engineering. Nat. Methods 2019, 16 (8), 687−694.

(78) Madani, A.; Krause, B.; Greene, E. R.; Subramanian, S.; Mohr, B. P.; Holton, J. M.; Olmos Jr, J. L.; Xiong, C.; Sun, Z. Z.; Socher, R.; Fraser, J. S.; Naik, N. Large language models generate functional protein sequences across diverse families. Nat. Biotechnol. 2023, 41 (8), 1099−1106.

(79) Handelsman, J. Metagenomics: application of genomics to uncultured microorganisms. Microbiol. Molecular Biol. Rev. 2004, 68 (4), 669−685.

(80) Xie, Y.; An, J.; Yang, G.; Wu, G.; Zhang, Y.; Cui, L.; Feng, Y. Enhanced enzyme kinetic stability by increasing rigidity within the active site. J. Biol. Chem. 2014, 289 (11), 7994−8006.

(81) Xu, Z.; Cen, Y. K.; Zou, S. P.; Xue, Y. P.; Zheng, Y. G. Recent advances in the improvement of enzyme thermostability by structure modification. Crit. Rev. Biotechnol. 2020, 40 (1), 83−98.

(82) Yang, H.; Liu, L.; Li, J.; Chen, J.; Du, G. Rational design to improve protein thermostability: recent advances and prospects. ChemBioEng Rev. 2015, 2 (2), 87−94.

(83) Nezhad, N. G.; Rahman, R. N. Z. R. A.; Normi, Y. M.; Oslan, S. N.; Shariff, F. M.; Leow, T. C. Thermostability engineering of industrial enzymes through structure modification. Appl. Microbiol. Biotechnol. 2022, 106 (13), 4845−4866.

(84) Crean, R. M.; Gardner, J. M.; Kamerlin, S. C. Harnessing conformational plasticity to generate designer enzymes. J. Am. Chem. Soc. 2020, 142 (26), 11324−11342.

(85) Chaturvedi, S. S.; Bím, D.; Christov, C. Z.; Alexandrova, A. N. From random to rational: improving enzyme design through electric fields, second coordination sphere interactions, and conformational dynamics. Chem. Sci. 2023, 14 (40), 10997−11011.

(86) Lipsh-Sokolik, R.; Fleishman, S. J. Addressing epistasis in the design of protein function. Proc. Natl. Acad. Sci. U. S. A. 2024, 121 (34), No. e2314999121.

(87) Osuna, S. The challenge of predicting distal active site mutations in computational enzyme design. Wiley Interdiscip. Rev.: Comput. Mol. Sci. 2021, 11 (3), No. e1502.

(88) Wittmund, M.; Cadet, F.; Davari, M. D. Learning epistasis and residue coevolution patterns: Current trends and future perspectives for advancing enzyme engineering. ACS Catal. 2022, 12 (22), 14243− 14263.

(89) Chowdhury, R.; Maranas, C. D. From directed evolution to computational enzyme engineeringA review. AIChE J. 2020, 66 (3), No. e16847.

(90) Directed Enzyme Evolution: Advances and Applications; Alcalde, M., Ed.; Springer, 2017.

(91) McCullum, E. O.; Williams, B. A.; Zhang, J.; Chaput, J. C. Random mutagenesis by error-prone PCR. In In Vitro Mutagenesis Protocols, 3rd ed.; 2010; Vol. 634, pp 103−109.

(92) Cirino, P. C.; Mayer, K. M.; Umeno, D.Generating mutant libraries using error-prone PCR. In Directed evolution library creation: Methods and protocols; Humana Press: Totowa, NJ, 2003; Vol. 231, pp 3−9.

(93) Khan, M. F. Enhancing stability of enzymes for industrial applications: Molecular insights and emerging approaches. World J. Microbiol. Biotechnol. 2025, 41 (10), 362.

(94) Davis, A. M.; Plowright, A. T.; Valeur, E. Directing evolution: the next revolution in drug discovery? Nat. Rev. Drug Discovery 2017, 16 (10), 681−698.

(95) Wang, Y.; Xue, P.; Cao, M.; Yu, T.; Lane, S. T.; Zhao, H. Directed evolution: methodologies and applications. Chem. Rev. 2021, 121 (20), 12384−12444.

(96) Golly, M. K.; Ma, H.; Yuqing, D.; Wu, P.; Dabbour, M.; Sarpong, F.; Farooq, M. Enzymolysis of walnut (Juglans regia L.) meal protein: Ultrasonication-assisted alkaline pretreatment impact on kinetics and thermodynamics. J. Food Biochem. 2019, 43 (8), No. e12948.

(97) Mintah, B. K.; He, R.; Dabbour, M.; Agyekum, A. A.; Xing, Z.; Golly, M. K.; Ma, H. Sonochemical action and reaction of edible insect protein: Influence on enzymolysis reaction-kinetics, free-Gibbs, structure, and antioxidant capacity. J. Food Biochem. 2019, 43 (9), No. e12982.

(98) Xiong, W.; Liu, B.; Shen, Y.; Jing, K.; Savage, T. R. Protein engineering design from directed evolution to de novo synthesis. Biochem. Eng. J. 2021, 174, No. 108096.

(99) Kang, Z.; Zhang, J.; Jin, P.; Yang, S. Directed evolution combined with synthetic biology strategies expedite semi-rational engineering of genes and genomes. Bioengineered 2015, 6 (3), 136− 140.

<!-- page 16 | read_via: text-layer -->

(100) Dinmukhamed, T.; Huang, Z.; Liu, Y.; Lv, X.; Li, J.; Du, G.; Liu, L. Current advances in design and engineering strategies of industrial enzymes. Systems Microbiology Biomanufacturing 2021, 1 (1), 15−23.

(101) Chen, J.; Jiang, G.; Tian, Y. Enhanced catalytic activity of a novel trypsin by semi-rational design with mechanistic insights from molecular simulations. Food Chem.: Molecular Sci. 2025, 11, No. 100275.

(102) Zhao, M.; Pan, X.; Chen, J.; Shang, J.; Zhang, Y.; Zhang, C.; Guo, L.; Qi, X. Unlocking bioinformatics and structural insights of a novel thermo-alkaline pectate lyase ScpB from Phytophthora parasitica INRA-310. Food Bioscience 2025, 73, No. 107662.

(103) Zhao, Y.; Chen, K.; Yang, H.; Wang, Y.; Liao, X. Semirational design based on consensus sequences to balance the enzyme activity-stability trade-off. J. Agric. Food Chem. 2024, 72 (12), 6454−6462.

(104) Lutz, S. Beyond directed evolutionsemi-rational protein engineering and design. Curr. Opin. Biotechnol. 2010, 21 (6), 734− 743.

(105) Pang, C.; Liu, S.; Zhang, G.; Zhou, J.; Du, G.; Li, J. Improving the catalytic efficiency of Pseudomonas aeruginosa lipoxygenase by semi-rational design. Enzyme Microb. Technol. 2023, 162, No. 110120.

(106) Ramon Tomé Oliveira, A.; da Silva Aires, F. I.; Nascimento Dari, D.; de Matos Filho, J. R.; Dos Santos, K. M.; Simão Neto, F.; Lucas de Souza Magalhães, F.; da Silva Sousa, P.; Junior, P. G. D. S.; Melo, R. L. F.; Cornet, I.; et al. Review on lipase-catalyzed flavor synthesis: global trends and advances. J. Agric. Food Chem. 2025, 73 (28), 17315−17330.

(107) Herrmann, K. R.; Ruff, A. J.; Infanzón, B.; Schwaneberg, U. Engineered phytases for emerging biotechnological applications beyond animal feeding. Appl. Microbiol. Biotechnol. 2019, 103 (16), 6435−6448.

(108) Reetz, M. T.; Carballeira, J. D. Iterative saturation mutagenesis (ISM) for rapid directed evolution of functional enzymes. Nat. Protoc. 2007, 2 (4), 891−903.

(109) Lutz, S. Beyond directed evolutionsemi-rational protein engineering and design. Curr. Opin. Biotechnol. 2010, 21 (6), 734− 743.

(110) Fokum, E.; Zabed, H. M.; Guo, Q.; Yun, J.; Yang, M.; Pang, H.; An, Y.; Li, W.; Qi, X. Metabolic engineering of bacterial strains using CRISPR/Cas9 systems for biosynthesis of value-added products. Food Bioscience 2019, 28, 125−132.

(111) Liu, J.; Hu, Y.; Gu, W.; Lan, H.; Zhang, Z.; Jiang, L.; Xu, X. Research progress on the application of cell-free synthesis systems for enzymatic processes. Crit. Rev. Biotechnol. 2023, 43 (6), 938−955.

(112) Baghban, R.; Farajnia, S.; Rajabibazl, M.; Ghasemi, Y.; Mafi, A.; Hoseinpoor, R.; Rahbarnia, L.; Aria, M. Yeast expression systems: overview and recent advances. Mol. Biotechnol. 2019, 61 (5), 365− 384.

(113) Chen, R. Bacterial expression systems for recombinant protein production: E. coli and beyond. Biotechnol. Adv. 2012, 30 (5), 1102− 1107.

(114) Guo, Q.; Zabed, H.; Zhang, H.; Wang, X.; Yun, J.; Zhang, G.; Yang, M.; Sun, W.; Qi, X. Optimization of fermentation medium for a newly isolated yeast strain (Zygosaccharomyces rouxii JM-C46) and evaluation of factors affecting biosynthesis of D-arabitol. LWT 2019, 99, 319−327.

(115) Hou, X.; Dai, C.; Tang, Y.; Xing, Z.; Mintah, B. K.; Dabbour, M.; Ding, Q.; He, R.; Ma, H. Thermophilic solid-state fermentation of rapeseed meal and analysis of microbial community diversity. LWT 2019, 116, No. 108520.

(116) Ni, X.; Feng, T.; Zhang, Y.; Lin, Z.; Kong, F.; Zhang, X.; Lu, Q.; Zhao, Y.; Zou, B. Application progress of immobilized enzymes in the catalytic synthesis of 1, 3-dioleoyl-2-palmitoyltriglyceride structured lipids. Foods 2025, 14 (3), 475.

(117) Qu, L.; Zhang, X.; Chu, Y.; Zhang, Y.; Lin, Z.; Kong, F.; Ni, X.; Zhao, Y.; Lu, Q.; Zou, B. Research progress on nanotechnologydriven enzyme biosensors for electrochemical detection of biological pollution and food contaminants. Foods 2025, 14 (7), 1254.

(118) Zhang, Y.; Feng, T.; Ni, X.; Xia, J.; Suo, H.; Yan, L.; Zou, B. Immobilized lipase based on SBA-15 adsorption and gel embedding for catalytic synthesis of isoamyl acetate. Food Biosci. 2024, 60, No. 104427.

(119) Wang, J.; Zeng, Y.; Wang, W. Recent Advances in Enzyme Activity Assay Methods: A Systematic Review of Emerging Technologies and Applications. Anal. Chem. 2026, 98, 4396 DOI: 10.1021/acs.analchem.5c04502.

(120) Ciuffreda, P.; Xynomilakis, O.; Casati, S.; Ottria, R. Fluorescence-based enzyme activity assay: ascertaining the activity and inhibition of endocannabinoid hydrolytic enzymes. Int. J. Mol. Sci. 2024, 25 (14), 7693.

(121) Han, C.; Xiao, Y.; Liu, Z.; Du, D.; Li, M. Cascade amplifying aptasensor for positively correlated detecting OTA: Based on DNase I-assisted cyclic enzyme digestion and AgNPs@ gel-enhanced fluorescence. Food Control 2023, 153, No. 109970.

(122) Sun, Y.; Huang, Y.; Lu, T.; Chen, X. Temporal kinetics of changes in color, phytochemicals, γ-aminobutyric acid, enzyme activity and antioxidant activity of coffee leaves during postharvest storage. Scientia Horticulturae 2022, 304, No. 111360.

(123) Cao, H.; Wang, X.; Liu, J.; Sun, Z.; Yu, Z.; Battino, M.; El-Seedi, H.; Guan, X. Mechanistic insights into the changes of enzyme activity in food processing under microwave irradiation. Compr. Rev. Food Sci. Food Saf. 2023, 22 (3), 2465−2487.

(124) Chen, Z.; Chen, J.; Ni, D.; Xu, W.; Zhang, W.; Mu, W. Microbial dextran-hydrolyzing enzyme: Properties, structural features, and versatile applications. Food Chem. 2024, 437, No. 137951.

(125) Sun, Y.; Xie, W.; Ding, F.; Ruan, Q.; Kai, G.; Qu, W.; Chen, X. Cloning and Characterization of Recombinant Glutamate Decarboxylase from Coffea arabica Leaves: Structural Insights and Ultrasound-Induced Modifications. J. Agric. Food Chem. 2025, 73 (22), 13684− 13698.

(126) Sharma, A.; Gupta, G.; Ahmad, T.; Mansoor, S.; Kaur, B. Enzyme engineering: current trends and future perspectives. Food Reviews International 2019, 39−55.

(127) Younus, H. Oxidoreductases: Overview and Practical Applications. In Biocatalysis: Enzymatic Basics and Applications; Springer, 2019; pp 39−55.

(128) Dey, P.; Paul, T.; Shil, S.; Roy, R. Enzyme Engineering and Its Industrial Applications. In Introduction to Metabolic Engineering and Application; Springer, 2025; pp 331−364.

(129) Mu, Y.; Sun, J.; Wang, S.; Wang, L.; Wang, L.; Xu, B. Study of the interfacial activity of wheat germ lipase. Quality Assurance Safety Crops Foods 2019, 11 (6), 491−498.

(130) Zhang, X.; Yang, H.; Zheng, X.; Zhao, L.; Gu, X.; Wang, K.; Apaliya, M. T.; Ahima, J.; Zhang, H. Protein and transcript profiling analysis of the response of Yarrowia lipolytica Y-2 in the degradation of ochratoxin A. Ann. Appl. Biol. 2019, 175 (1), 98−110.

(131) Zhao, M.; Chen, J.; Pan, X.; Zabed, H. M.; Arsalan, A.; Qi, X. Advances in Pectinase Engineering for Food Bioprocessing: Novel Sources, Mechanisms, and Optimization Strategies. J. Agric. Food Chem. 2025, 73 (37), 23078−23097.

(132) Xu, B.; Wang, L. K.; Miao, W. J.; Wu, Q. F.; Liu, Y. X.; Sun, Y.; Gao, C. Thermal versus microwave inactivation kinetics of lipase and lipoxygenase from wheat germ. J. Food Process Eng. 2016, 39 (3), 247−255.

(133) He, R.; Xing, H.; Wang, Z.; Ding, W.; Zhu, P.; Liu, B.; Ma, H. Establishment of an enzymatic membrane reactor for angiotensin-converting enzyme inhibitory peptides preparation from wheat germ protein isolates. J. Food Process Eng. 2016, 39 (3), 296−305.

(134) Han, J.; Feng, H.; Wu, J.; Li, Y.; Zhou, Y.; Wang, L.; Luo, P.; Wang, Y. Construction of multienzyme co-immobilized hybrid nanoflowers for an efficient conversion of cellulose into glucose in a cascade reaction. J. Agric. Food Chem. 2021, 69 (28), 7910−7921.

(135) Wang, Z.; Dai, Y.; Azi, F.; Wang, Z.; Xu, W.; Wang, D.; Dong, M.; Xia, X. Constructing protein-scaffolded multienzyme assembly enhances the coupling efficiency of the P450 system for efficient daidzein biosynthesis from (2 S)-naringenin. J. Agric. Food Chem. 2024, 72 (11), 5849−5859.

<!-- page 17 | read_via: text-layer -->

(136) Zhang, Y.; Ma, H.; Wang, B.; Qu, W.; Wali, A.; Zhou, C. Relationships between the structure of wheat gluten and ACE inhibitory activity of hydrolysate: stepwise multiple linear regression analysis. J. Sci. Food Agric. 2016, 96 (10), 3313−3320.

(137) Xiang, J.; Dabbour, M.; Gao, X.; Mintah, B. K.; Yang, Y.; Ren, W.; He, R.; Dai, C.; Ma, H. Influence of low-intensity ultrasound on ε-polylysine production: intracellular ATP and key biosynthesis enzymes during Streptomyces albulus fermentation. Foods 2022, 11 (21), 3525.

(138) Mazurenko, S.; Prokop, Z.; Damborsky, J. Machine learning in enzyme engineering. ACS Catal. 2020, 10 (2), 1210−1223.

(139) Leng, W.; Li, Y.; Yuan, L.; Li, X.; Gao, R. Functional and Mechanistic Dissection of Protein Glutaminase PG3 and Its Rational Engineering for Enhanced Modification of Myofibrillar Proteins. J. Agric. Food Chem. 2024, 72 (38), 21122−21135.

(140) Wu, Y.; Wang, Q.; Zabed, H. M.; Zhao, M.; Qi, X. Biosensor-assisted evolution of a β-glucosidase for enzymatic robustness and in vivo cellobiose metabolism in Escherichia coli. J. Agric. Food Chem. 2025, 73 (20), 12392−12402.

(141) Hilvert, D. Spiers memorial lecture: Engineering biocatalysts. Faraday Discuss. 2024, 252, 9−28.

(142) Lv, F.; Zhang, J.; You, S.; Qi, W. From traditional to AI-driven: The evolution of intelligent enzyme engineering for biocatalysis. Biotechnol. Adv. 2026, 87, No. 108788.

(143) Shi, Z.; Xu, S.; Xue, S.; Chen, K.; Lu, Y.; Wang, F.; Long, S.; Tian, Y.; Zhang, P.; Wang, J.; Gu, Y.; et al. From Machine Learning to Multimodal Models: The AI Revolution in Enzyme Engineering. BioDesign Res. 2026, 8, No. 100044.

(144) Jiang, Y.; Ran, X.; Yang, Z. J. Data-driven enzyme engineering to identify function-enhancing enzymes. Protein Eng., Design Selection 2023, 36, No. gzac009.

(145) Ryu, J. Y.; Kim, H. U.; Lee, S. Y. Deep learning enables high-quality and high-throughput prediction of enzyme commission numbers. Proc. Natl. Acad. Sci. U. S. A. 2019, 116 (28), 13996−14001.

(146) Tenhaef, N.; Stella, R.; Frunzke, J.; Noack, S. Automated rational strain construction based on high-throughput conjugation. ACS Synth. Biol. 2021, 10 (3), 589−599.

(147) Yuan, L.; Shafaei, S.; Zhao, H. Enzyme property prediction using artificial intelligence. Curr. Opin. Chem. Eng. 2026, 51, No. 101208.

(148) Conejero-Muriel, M.; Rodríguez-Ruiz, I.; Martínez-Rodríguez, S.; Llobera, A.; Gavira, J. A. McCLEC, a robust and stable enzymatic based microreactor platform. Lab Chip 2015, 15 (20), 4083−4089.

(149) Payne, E. M.; Holland-Moritz, D. A.; Sun, S.; Kennedy, R. T. High-throughput screening by droplet microfluidics: perspective into key challenges and future prospects. Lab Chip 2020, 20 (13), 2247− 2262.

(150) Abramson, J.; Adler, J.; Dunger, J.; Evans, R.; Green, T.; Pritzel, A.; Ronneberger, O.; Willmore, L.; Ballard, A. J.; Bambrick, J.; Bodenstein, S. W.; et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 2024, 630 (8016), 493−500.

(151) Cui, X. C.; Zheng, Y.; Liu, Y.; Yuchi, Z.; Yuan, Y. J. AI-driven de novo enzyme design: Strategies, applications, and future prospects. Biotechnol. Adv. 2025, 82, No. 108603.

(152) Luo, D.; Ji, H.; Hu, B.; Cai, J.; Wen, K.; Qu, X.; Cao, M.; Zhao, X.; Wang, B. A Multimodal Ensemble Framework for Optimal Mutant Prediction and Computational Enzyme Engineering. Angew. Chem., Int. Ed. 2026, 65 (6), No. e21396.

(153) Chen, L.; Zhang, Z.; Li, Z.; Li, R.; Huo, R.; Chen, L.; Wang, D.; Luo, X.; Chen, K.; Liao, C.; Zheng, M. Learning protein fitness landscapes with deep mutational scanning data from multiple sources. Cell Systems 2023, 14 (8), 706−721. e5.

(154) Fowler, D. M.; Fields, S. Deep mutational scanning: a new style of protein science. Nat. Methods 2014, 11 (8), 801−807.

(155) Wang, Y.; Han, S.; Wang, Y.; Liang, Q.; Luo, W. Artificial intelligence technology assists enzyme prediction and rational design. J. Agric. Food Chem. 2025, 73 (12), 7065−7073.

(156) Liu, T.; Zhai, S.; Zhan, X.; Siu, S. W. Data-driven revolution of enzyme catalysis from the perspective of reactions, pathways, and enzymes. Cell Rep. Phys. Sci. 2025, 6 (3), 102466 DOI: 10.1016/j.xcrp.2025.102466.

(157) Hu, J.; Wang, G.; Hou, M.; Du, S.; Han, J.; Yu, Y.; Gao, H.; He, D.; Shi, J.; Lee, Y. W.; Mohamed, S. R.; et al. New hydrolase from Aeromicrobium sp. HA for the biodegradation of zearalenone: Identification, mechanism, and application. J. Agric. Food Chem. 2023, 71 (5), 2411−2420.

(158) Kanwal, R.; Rehman, A.; Irfan, M.; Murtaza, M. S.; Tufail, T.; Murtaza, M. A.; Alsulami, T.; Khalifa, I.; Miao, S. Investigating the impact of enzyme diversity in producing edible bird nest protein hydrolysates: Techno-functional, structural, molecular docking, and in vitro digestibility. Food Struct. 2025, 43, No. 100415.

(159) Wang, Q.; Zhao, M.; Zabed, H. M.; Tang, X.; Chen, J.; Wang, J.; Li, H.; Qi, X. Data-driven mining of a thermostable lipase with molecular insights into mechanisms of its substrate specificity. J. Agric. Food Chem. 2025, 73 (28), 17739−17749.

(160) Sun, L.; Tang, D. J.; Zhang, Q. N.; Li, L. L.; Zhang, L.; Zan, X. Y.; Cui, F. J.; Sun, L.; Sun, W. J. The Role of Glyceraldehyde-3-Phosphate Dehydrogenase in 2-Ketogluconic Acid Industrial Production Strain Pseudomonas plecoglossicida JUIM01. Foods 2025, 14 (22), 3830.

(161) Leng, W.; Li, Y.; Liang, X.; Li, X.; Gao, R. Discovery and mechanistic analysis of a novel source protein glutaminase PG5 and its potential application. Food Chem. 2024, 457, No. 140121.

(162) Xiong, W.; Zhang, Y.; Guo, L.; Zhao, S.; Zhang, D.; Wu, Z.; Cai, S. Effects and mechanisms of a novel peptide LADW on angiotensin I-converting enzyme and vascular function and its gastrointestinal stability: An in vitro and in silico study. Food Biosci. 2025, 71, No. 107345.

(163) Zhang, Y.; Zhao, Y. F.; Zhu, X. L.; Peng, Y. Z.; Khurshid, M.; Herman, R. A.; Lv, X.; Li, J.; Ling, M. X.; Wang, J.; You, S. Bioengineering GH10 xylanase through rational design and MD simulation: Enhanced thermal stability and bioenergy synergies with cellulase. Ind. Crops Prod. 2025, 234, No. 121606.

(164) Yang, Y.; Thorhallsson, A. T.; Rovira, C.; Holck, J.; Meyer, A. S.; Yang, H.; Zeuner, B. Improved enzymatic production of the fucosylated human milk oligosaccharide LNFP II with GH29B α-1, 3/4-L-fucosidases. J. Agric. Food Chem. 2024, 72 (19), 11013−11028.

(165) Bratovic, M.; Buller, R.; Mazurenko, S.; Yang, Y. Machine learning applied to biocatalysis research, 2025.

(166) Kunka, A.; Marques, S. M.; Havlasek, M.; Vasina, M.; Velatova, N.; Cengelova, L.; Kovar, D.; Damborsky, J.; Marek, M.; Bednar, D.; Prokop, Z. Advancing enzyme’s stability and catalytic efficiency through synergy of force-field calculations, evolutionary analysis, and machine learning. ACS Catal. 2023, 13 (19), 12506− 12518.

(167) Ali, R.; Zhang, Y. Machine learning meets enzyme engineering: examples in the design of polyethylene terephthalate hydrolases. Front. Chem. Sci. Eng. 2024, 18 (12), 149.

(168) Zeng, Z.; Jin, J.; Xu, R.; Luo, X.Benchmarking and Experimental Validation of Machine Learning Strategies for Enzyme Engineering bioRxiv 20262026.03. 29.715152.

(169) Kroll, A.; Lercher, M. J. DLKcat cannot predict meaningful k cat values for mutants and unfamiliar enzymes. Biology Methods Protocols 2024, 9 (1), No. bpae061.

(170) Malli, A.; Vasyutyn, D.; Kim, J. R. Advances in Machine Learning Models for Predicting Enzyme Kinetic Parameters. J. Chem. Inf. Model. 2026, 66 (1), 42−60.

(171) Wang, J.; Zabed, H. M.; Lai, X.; Zhang, G.; Qi, X. Multifaceted engineering of xylanase guided by structural insights to enhance thermal stability and catalytic functionality. J. Agric. Food Chem. 2025, 73 (22), 13756−13766.

(172) Yang, J.; Anishchenko, I.; Park, H.; Peng, Z.; Ovchinnikov, S.; Baker, D. Improved protein structure prediction using predicted interresidue orientations. Proc. Natl. Acad. Sci. U. S. A. 2020, 117 (3), 1496−1503.

<!-- page 18 | read_via: text-layer -->

(173) Wu, Y.; Chen, L.; Yang, N.; Sun, Z. Research Progress of Deep Learning-Based Artificial Intelligence Technology in Pest and Disease Detection and Control. Agriculture 2025, 15 (19), 2077.

(174) Abriata, L. A.; Tamò, G. E.; Dal Peraro, M. A further leap of improvement in tertiary structure prediction in CASP13 prompts new routes for future assessments. Proteins: Struct., Funct., Bioinf. 2019, 87 (12), 1100−1112.

(175) Hou, J.; Wu, T.; Cao, R.; Cheng, J. Protein tertiary structure modeling driven by deep learning and contact distance prediction in CASP13. Proteins 2019, 87 (12), 1165−1178.

(176) Xu, J. Distance-based protein folding powered by deep learning. Proc. Natl. Acad. Sci. U. S. A. 2019, 116 (34), 16856−16865.

(177) Evans, R.; Jumper, J.; Kirkpatrick, J.; Sifre, L.; Green, T.; Qin, C.; Zidek, A.; Nelson, A.; Bridgland, A.; Penedones, H.; Petersen, S. De novo structure prediction with deeplearning based scoring. Annu. Rev. Biochem. 2018, 77 (6), 363−382.

(178) Yim, J.; Trippe, B. L.; De Bortoli, V.; Mathieu, E.; Doucet, A.; Barzilay, R.; Jaakkola, T. SE (3) diffusion model with application to protein backbone generation, 2023, arXiv:2302.02277. arXiv.org e-Print archive https://arxiv.org/abs/2302.02277.

(179) Weigmann, K. F.; Bornscheuer, U. T.; Doerr, M. Advances and critical evaluation of autonomous protein engineering: towards transparent, accessible, and reproducible platforms. Curr. Opin. Biotechnol. 2026, 97, No. 103395.

(180) Merlicek, L. P.; Neumann, J.; Lear, A.; Degiorgi, V.; de Waal, M. M.; Cotet, T. S.; Mulholland, A. J.; Bunzel, H. A. Ai. zymes: A modular platform for evolutionary enzyme design. Angew. Chem., Int. Ed. 2025, 64 (27), No. e202507031.

(181) Rapp, J. T.; Bremer, B. J.; Romero, P. A. Self-driving laboratories to autonomously navigate the protein fitness landscape. Nat. Chem. Eng. 2024, 1 (1), 97−107.

(182) Hu, R.; Fu, L.; Chen, Y.; Chen, J.; Qiao, Y.; Si, T. Protein engineering via Bayesian optimization-guided evolutionary algorithm and robotic experiments. Briefings Bioinf. 2023, 24 (1), No. bbac570.

(183) Meier, J.; Rao, R.; Verkuil, R.; Liu, J.; Sercu, T.; Rives, A. Language models enable zero-shot prediction of the effects of mutations on protein function. Adv. Neural Inf. Process. Syst. 2021, 34, 29287−29303.

(184) Notin, P.; Kollasch, A.; Ritter, D.; Van Niekerk, L.; Paul, S.; Spinner, H.; Rollins, N.; Shaw, A.; Orenbuch, R.; Weitzman, R.; Frazer, J.; et al. Proteingym: Large-scale benchmarks for protein fitness prediction and design. Adv. Neural Inf. Process. Syst. 2023, 36, 64331−64379.

(185) Dauparas, J.; Anishchenko, I.; Bennett, N.; Bai, H.; Ragotte, R. J.; Milles, L. F.; Wicky, B. I.; Courbet, A.; de Haas, R. J.; Bethel, N.; Leung, P. J.; et al. Robust deep learning−based protein sequence design using ProteinMPNN. Science 2022, 378 (6615), 49−56.

(186) Wang, X.; Yang, P.; Zhao, B.; Liu, S. AI-assisted food enzymes design and engineering: A critical review. Systems Microbiol. Biomanufacturing 2023, 3 (1), 75−87.

(187) Jiang, Y.AI-Driven Functional Protein Design: Machine Learning Approaches for Screening and Optimization. In Proceedings of the 2025 International Symposium on Machine Learning and Social Computing 2025; pp 251−254.

(188) Zheng, X.; Liu, T.; Qu, X.; Sun, Z.; Zhao, X.; Xu, Y.; Wang, C.; Wang, C.; Cao, P.; Chen, Q. Deep learning-guided engineering of pectinase for enhanced catalytic performance in tobacco processing. Bioresour. Technol. 2026, 445, No. 134028.

(189) Ge, F.; Chen, G.; Qian, M.; Xu, C.; Liu, J.; Cao, J.; Li, X.; Hu, D.; Xu, Y.; Xin, Y.; Wang, D.; et al. Artificial intelligence aided lipase production and engineering for enzymatic performance improvement. J. Agric. Food Chem. 2023, 71 (41), 14911−14930.

(190) Singh, N.; Malik, S.; Gupta, A.; Srivastava, K. R. Revolutionizing enzyme engineering through artificial intelligence and machine learning. Emerging Top. Life Sci. 2021, 5 (1), 113−125.

(191) Sun, Y.; Chen, L.; Jing, Z.; Li, Y. Y.; Kim, D.; Gao, J. Y.; Noroozi, R.; Yi, G. Y.; Tetsassi Feugmo, C. G.; Klinkova, A.; Sask, K.; et al. Generative AI for the design of molecules: advances and challenges. J. Chem. Inf. Model. 2025, 65 (23), 12668−12690.

(192) Kumar, P.; Sinha, R.; Shukla, P. Artificial intelligence and synthetic biology approaches for human gut microbiome. Crit. Rev. Food Sci. Nutr. 2022, 62 (8), 2103−2121.

(193) Liao, L.; Xie, M.; Zheng, X.; Zhou, Z.; Deng, Z.; Gao, J. Molecular insights fast-tracked: AI in biosynthetic pathway research. Nat. Prod. Rep. 2025, 42 (5), 911−936.

(194) Ji, T.; Liaqat, F.; Khazi, M. I.; Liaqat, N.; Nawaz, M. Z.; Zhu, D. Lignin biotransformation: Advances in enzymatic valorization and bioproduction strategies. Ind. Crops Prod. 2024, 216, No. 118759.

(195) Ge, C.; Zhang, G.; Wang, Y.; Shao, D.; Song, X.; Wang, Z. Research Status and Development Trends of Artificial Intelligence in Smart Agriculture. Agriculture; Basel 2025, 15 (21), 2247 DOI: 10.3390/agriculture15212247.

(196) Goshisht, M. K. Machine learning and deep learning in synthetic biology: Key architectures, applications, and challenges. ACS Omega 2024, 9 (9), 9921−9945.

(197) Ding, K.; Chin, M.; Zhao, Y.; Huang, W.; Mai, B. K.; Wang, H.; Liu, P.; Yang, Y.; Luo, Y. Machine learning-guided co-optimization of fitness and diversity facilitates combinatorial library design in enzyme engineering. Nat. Commun. 2024, 15 (1), No. 6392.

(198) Bogdal, C.; Schellenberg, R.; Höpli, O.; Bovens, M.; Lory, M. Recognition of gasoline in fire debris using machine learning: Part I, application of random forest, gradient boosting, support vector machine, and naïve bayes. Forensic Sci. Int. 2022, 331, No. 111146.

(199) Praveena, M.; Jaiganesh, V. A literature review on supervised machine learning algorithms and boosting process. Int. J. Computer Applications 2017, 169 (8), 32−35.

(200) Wang, L.; Li, X.; Zhang, H.; Wang, J.; Jiang, D.; Xue, Z.; Wang, Y. A comprehensive review of protein language models, arXiv:2502.06881. arXiv.org e-Print archive https://arxiv.org/abs/2502.06881, 2025.

(201) Hu, Y.; Chapman, A.; Wen, G.; Hall, D. W. What can knowledge bring to machine learning?a survey of low-shot learning for structured data. ACM Trans. Intelligent Systems Technol. (TIST) 2022, 13 (3), 1−45.

(202) Murlidhar, P. S.; Sayed, S. A. Uncertainty Quantification in Machine Learning Predictions: A Bayesian Statistical Perspective. Int. J. Eng. Sci. Humanities 2024, 14 (3), 26−37.

(203) He, W.; Jiang, Z.; Xiao, T.; Xu, Z.; Li, Y. A survey on uncertainty quantification methods for deep learning ACM Computing Surveys 2026; Vol. 58 DOI: 10.1145/3786319.

(204) Kiouri, D. P.; Batsis, G. C.; Chasapis, C. T. Structure-based approaches for protein−protein interaction prediction using machine learning and deep learning. Biomolecules 2025, 15 (1), 141.

(205) Srivastava, G.; Liu, M.; Ni, X.; Pu, L.; Brylinski, M. Machine learning techniques to infer protein structure and function from sequences: A comprehensive review. Prediction Protein Secondary Structure 2025, 2867, 79−104.

(206) Zhang, Y.; Chen, Y.; Wang, C.; Lo, C. C.; Liu, X.; Wei, W.; Zhang, J. Prodconn-protein design using a convolutional neural network. Biophys. J. 2020, 118 (3), 43a−44a.

(207) Luo, Y.; Cai, J. Deep learning for the prediction of protein sequence, structure, function, and interaction: applications, challenges, and future directions. Current Proteomics 2025, 21 (6), 561− 579.

(208) Hanson, J.; Yang, Y.; Paliwal, K.; Zhou, Y. Improving protein disorder prediction by deep bidirectional long short-term memory recurrent neural networks. Bioinformatics 2017, 33 (5), 685−692.

(209) Wang, Y.; Li, Y.; Chen, J.; Lai, L. Modeling protein−ligand interactions for drug discovery in the era of deep learning Chem. Soc. Rev. 2025, DOI: 10.1039/d5cs00415b.

(210) Kozlovskii, I.; Popov, P. Computational methods for binding site prediction on macromolecules. Quart. Rev. Biophys. 2025, 58, No. e12.

(211) Le, N. Q. K. Leveraging transformers-based language models in proteome bioinformatics. Proteomics 2023, 23 (23−24), No. 2300011.

<!-- page 19 | read_via: text-layer -->

(212) Jia, L.; Yarlagadda, R.; Reed, C. C. Structure based thermostability prediction models for protein single point mutations with machine learning tools. PLoS One 2015, 10 (9), No. e0138022.

(213) Li, Z.; Luo, Y. Generalizable and scalable protein stability prediction with rewired protein generative models. Nat. Commun. 2026, 17 (1), No. 891.

(214) Mansoor, S.; Baek, M.; Juergens, D.; Watson, J. L.; Baker, D. Zero-shot mutation effect prediction on protein stability and function using RoseTTAFold. Protein Sci. 2023, 32 (11), No. e4780.

(215) Mastropietro, A.; Pasculli, G.; Bajorath, J. Learning characteristics of graph neural networks predicting protein−ligand affinities. Nat. Machine Intelligence 2023, 5 (12), 1427−1436.

(216) Yang, Z.; Zhong, W.; Lv, Q.; Dong, T.; Yu-Chian Chen, C. Geometric interaction graph neural network for predicting protein−ligand binding affinities from 3d structures (gign). J. Phys. Chem. Lett. 2023, 14 (8), 2020−2033.

(217) Rowaiye, A. B.; Folarin, A. A.; Akingbade, T.; Okoli, J. C.; Rowaiye, O. I.; Folorunso, T. R.; Bur, D. Advancing predictive modeling in computational chemistry through quantum chemistry, molecular mechanics, and machine learning. Discover Chem. 2025, 2 (1), 281.

(218) Pathan, I.; Raza, A.; Sahu, A.; Joshi, M.; Sahu, Y.; Patil, Y.; Raza, M. A. Revolutionizing pharmacology: AI-powered approaches in molecular modeling and ADMET prediction. Med. Drug Discovery 2025, 28, No. 100223.

(219) Wang, X.; Xu, K.; Tan, Y.; Liu, S.; Zhou, J. Possibilities of using de novo design for generating diverse functional food enzymes. Int. J. Mol. Sci. 2023, 24 (4), 3827.

(220) Mardikoraem, M.; Wang, Z.; Pascual, N.; Woldring, D. Generative models for protein sequence modeling: recent advances and future directions. Briefings Bioinf. 2023, 24 (6), No. bbad358.

(221) Guo, Z.; Liu, J.; Wang, Y.; Chen, M.; Wang, D.; Xu, D.; Cheng, J. Diffusion models in bioinformatics and computational biology. Nat. Rev. Bioeng. 2024, 2 (2), 136−154.

(222) Liu, G.; He, M.; Sun, L.; Cheng, F.; Zhang, Y. An autonomous LLM agent platform for computational binder design and conjugation-aware prioritization of antibody drug conjugates bioRxiv, 2026.

(223) Jumper, J.; Evans, R.; Pritzel, A.; Green, T.; Figurnov, M.; Ronneberger, O.; Tunyasuvunakool, K.; Bates, R.; Žídek, A.; Potapenko, A.; Bridgland, A.; et al. Highly accurate protein structure prediction with AlphaFold. Nature 2021, 596 (7873), 583−589.

(224) Ao, Y. F. Machine learning-assisted protein engineering for improving stereoselectivity. Chem. Catalysis 2025, 5 (8), 101442 DOI: 10.1016/j.checat.2025.101442.

(225) Ao, Y. F.; Dörr, M.; Menke, M. J.; Born, S.; Heuson, E.; Bornscheuer, U. T. Data-driven protein engineering for improving catalytic activity and selectivity. ChemBioChem 2024, 25 (3), No. e202300754.

(226) Zhang, S.; Zhang, J.; Zhu, Y. ProdaMatch: a fast and accurate active site matching algorithm for de novo enzyme design. Comput. Chem. Eng. 2020, 140, No. 106921.

(227) Bolon, D. N.; Voigt, C. A.; Mayo, S. L. De novo design of biocatalysts. Curr. Opin. Chem. Biol. 2002, 6 (2), 125−129.

(228) Ding, Q.; Liu, L. Reprogramming cellular metabolism to increase the efficiency of microbial cell factories. Crit. Rev. Biotechnol. 2024, 44 (5), 892−909.

(229) Fisher, A. K.; Freedman, B. G.; Bevan, D. R.; Senger, R. S. A review of metabolic and enzymatic engineering strategies for designing and optimizing performance of microbial cell factories. Comput. Struct. Biotechnol. J. 2014, 11 (18), 91−99.

(230) Sun, W. J.; Zhang, Q. N.; Li, L. L.; Qu, M. X.; Zan, X. Y.; Cui, F. J.; Zhou, Q.; Wang, D. M.; Sun, L. The functional characterization of the 6-phosphogluconate dehydratase operon in 2-ketogluconic acid industrial producing strain Pseudomonas plecoglossicida JUIM01. Foods 2024, 13 (21), 3444.

(231) Chen, J.; Zhang, M.; Xu, B.; Sun, J.; Mujumdar, A. S. Artificial intelligence assisted technologies for controlling the drying of fruits and vegetables using physical fields: A review. Trends Food Sci. Technol. 2020, 105, 251−260.

(232) Bai, L.; You, Q.; Zhang, C.; Sun, J.; Liu, L.; Lu, H.; Chen, Q. Advances and applications of machine learning and intelligent optimization algorithms in genome-scale metabolic network models. Systems Microbiol. Biomanufacturing 2023, 3 (2), 193−206.

(233) Raheja, Y.; Gaur, V. K.; Ainala, S. K.; Kumar, A.; Srivastava, J. K.; Chadha, B. S. Environmental Systems Engineering for Lignocellulosic Biorefineries Using AI and Genome-Scale Models. BioEnergy Res. 2026, 19 (1), 24.

(234) Kant, S.; Deepika; Roy, S. Integrative Multi-Omics and Artificial Intelligence: A New Paradigm for Systems Biology. OMICS: J. Integr. Biol. 2025, 29 (12), 576−587.

(235) Mukherjee, A.; Abraham, S.; Singh, A.; Balaji, S.; Mukunthan, K. S. From data to cure: a comprehensive exploration of multi-omics data analysis for targeted therapies. Mol. Biotechnol. 2025, 67 (4), 1269−1289.

(236) Helmy, M.; Elhalis, H.; Rashid, M. M.; Selvarajoo, K. Can digital twin efforts shape microorganism-based alternative food? Curr. Opin. Biotechnol. 2024, 87, No. 103115.

(237) Adeyeye, S. A. O.; Babu, A. S.; Subudhi, A.; Adeyeye, B. R. Precision fermentation processes for producing novel foods and its sustainable applications. J. Basic Microbiol. 2026, 66 (2), No. e70160.

(238) Matzko, R.; Konur, S. Technologies for design-build-test-learn automation and computational modelling across the synthetic biology workflow: a review. Network Modeling Analysis Health Informatics Bioinformatics 2024, 13 (1), 22.

(239) Gupta, S.; Kumar, D. AI-Driven Bioprospecting of Microbial Resources. In Genomic Intelligence; CRC Press, 2024; pp 257−275.

(240) Chen, G.; Khan, I. M.; He, W.; Li, Y.; Jin, P.; Campanella, O. H.; Zhang, H.; Huo, Y.; Chen, Y.; Yang, H.; Miao, M. Rebuilding the lid region from conformational and dynamic features to engineering applications of lipase in foods: Current status and future prospects. Compr. Rev. Food Sci. Food Saf. 2022, 21 (3), 2688−2714.

(241) Zhang, L.; Liao, B.; Liu, D.; Jiang, Q.; Sun, Q. Artificial Intelligence empowered evolution in medicine food homology: Innovations, Challenges, and Future Prospects. Food Bioscience 2025, 69, No. 106928.

(242) Zhu, Y.; Zhang, S.; Tang, S.; Gao, Q. Research progress and applications of artificial intelligence in agricultural equipment. Agriculture 2025, 15 (15), 1703.

(243) Jayan, H.; Min, W.; Guo, Z. Applications of artificial intelligence in food industry. Foods 2025, 14, 1241.

(244) HamediRad, M.; Chao, R.; Weisberg, S.; Lian, J.; Sinha, S.; Zhao, H. Towards a fully automated algorithm driven platform for biosystems design. Nat. Commun. 2019, 10 (1), No. 5150.

(245) Jervis, A. J.; Carbonell, P.; Vinaixa, M.; Dunstan, M. S.; Hollywood, K. A.; Robinson, C. J.; Rattray, N. J.; Yan, C.; Swainston, N.; Currin, A.; Sung, R.; et al. Machine learning of designed translational control allows predictive pathway optimization in Escherichia coli. ACS Synth. Biol. 2019, 8 (1), 127−136.

(246) Kavšček, M.; Bhutada, G.; Madl, T.; Natter, K. Optimization of lipid production with a genome-scale model of Yarrowia lipolytica. BMC Systems Biol. 2015, 9 (1), 72.

(247) McNaughton, A. D.; Bredeweg, E. L.; Manzer, J.; Zucker, J.; Munoz Munoz, N.; Burnet, M. C.; Nakayasu, E. S.; Pomraning, K. R.; Merkley, E. D.; Dai, Z.; Chrisler, W. B.; et al. Bayesian inference for integrating Yarrowia lipolytica multiomics datasets with metabolic modeling. ACS Synth. Biol. 2021, 10 (11), 2968−2981.

(248) Zhang, J.; Petersen, S. D.; Radivojevic, T.; Ramirez, A.; Pérez-Manríquez, A.; Abeliuk, E.; Sánchez, B. J.; Costello, Z.; Chen, Y.; Fero, M. J.; Martin, H. G.; et al. Combining mechanistic and machine learning models for predictive engineering and optimization of tryptophan metabolism. Nat. Commun. 2020, 11 (1), No. 4880.

(249) Lu, X.; Cao, M.; Ma, M.; Wu, Y.; Qu, M.; Du, F.; Ji, R.; Duan, M.; Dong, L.; Liu, K.; Zhang, X.; Luo, Z. Accelerating Enzyme Engineering With Artificial Intelligence in Biocatalysis: Challenges and Opportunities. Food Bioeng. 2025, 4 (4), 589−611.

<!-- page 20 | read_via: text-layer -->

(250) Mao, S.; Jiang, J.; Xiong, K.; Chen, Y.; Yao, Y.; Liu, L.; Liu, H.; Li, X. Enzyme engineering: Performance optimization, novel sources, and applications in the food industry. Foods 2024, 13 (23), 3846.

(251) Yao, Y. Y.; Ye, Y.; Xiong, K.; Mao, S. C.; Jiang, J. W.; Chen, Y. Q.; Li, X.; Liu, H. B.; Liu, L. C.; Cai, B.; Song, S. Current Progress and Future Directions of Enzyme Technology in Food Nutrition: A Comprehensive Review of Processing, Nutrition, and Functional Innovation. Foods 2026, 15 (2), 402.

(252) Lin, Z.; Akin, H.; Rao, R.; Hie, B.; Zhu, Z.; Lu, W.; Smetanin, N.; Verkuil, R.; Kabeli, O.; Shmueli, Y.; dos Santos Costa, A.; et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. Science 2023, 379 (6637), 1123−1130.

(253) Baek, M.; DiMaio, F.; Anishchenko, I.; Dauparas, J.; Ovchinnikov, S.; Lee, G. R.; Wang, J.; Cong, Q.; Kinch, L. N.; Schaeffer, R. D.; Millán, C.; et al. Accurate prediction of protein structures and interactions using a three-track neural network. Science 2021, 373 (6557), 871−876.

(254) Fox, R. J.; Davis, S. C.; Mundorff, E. C.; Newman, L. M.; Gavrilovic, V.; Ma, S. K.; Chung, L. M.; Ching, C.; Tam, S.; Muley, S.; Grate, J.; et al. Improving catalytic function by ProSAR-driven enzyme evolution. Nat. Biotechnol. 2007, 25 (3), 338−344.

(255) Repecka, D.; Jauniskis, V.; Karpus, L.; Rembeza, E.; Rokaitis, I.; Zrimec, J.; Poviloniene, S.; Laurynenas, A.; Viknander, S.; Abuajwa, W.; Savolainen, O.; et al. Expanding functional protein sequence spaces using generative adversarial networks. Nat. Machine Intelligence 2021, 3 (4), 324−333.

(256) Hopf, T. A.; Ingraham, J. B.; Poelwijk, F. J.; Schärfe, C. P.; Springer, M.; Sander, C.; Marks, D. S. Mutation effects predicted from sequence co-variation. Nat. Biotechnol. 2017, 35 (2), 128−135.

(257) Senn, H. M.; Thiel, W. QM/MM methods for biomolecular systems. Angew. Chem., Int. Ed. 2009, 48 (7), 1198−1229.

(258) Leaver-Fay, A.; Tyka, M.; Lewis, S. M.; Lange, O. F.; Thompson, J.; Jacak, R.; Kaufman, K. W.; Renfrew, P. D.; Smith, C. A.; Sheffler, W.; Davis, I. W.; et al. ROSETTA3: an object-oriented software suite for the simulation and design of macromolecules. Methods Enzymol. 2011, 487, 545−574.

(259) Vanella, R.; Kovacevic, G.; Doffini, V.; de Santaella, J. F.; Nash, M. A. J. C. C. High-throughput screening, next generation sequencing and machine learning: advanced methods in enzyme engineering. Chem. Commun. 2022, 58 (15), 2455−2467.

(260) Yao, M.; Yang, Y.; Fan, J.; Ma, C.; Liu, X.; Wang, Y.; Wang, B.; Sun, Z.; McClements, D. J.; Zhang, J.; Liu, L.; et al. Production, purification, and functional properties of microbial fibrinolytic enzymes produced by microorganism obtained from soy-based fermented foods: developments and challenges. Crit. Rev. Food Sci. Nutr. 2024, 64 (12), 3725−3750.

(261) Zhang, Y.; Luo, L.; Li, J.; Li, S.; Qu, W.; Ma, H.; Oladejo, A. O.; Ye, X. In-situ and real-time monitoring of enzymatic process of wheat gluten by miniature fiber NIR spectrometer. Food Res. Int. 2017, 99, 147−154.

(262) Rong, J.; Zhou, Z.; Wang, Y.; Han, J.; Li, C.; Zhang, W.; Ni, L. Immobilization of horseradish peroxidase on multi-armed magnetic graphene oxide composite: Improvement of loading amount and catalytic activity. Food Technol. Biotechnol. 2019, 57 (2), 260−271.

(263) Leng, W.; Gao, R.; Wu, X.; Zhou, J.; Sun, Q.; Yuan, L. 2021. Genome sequencing of cold-adapted Planococcus bacterium isolated from traditional shrimp paste and protease identification. J. Sci. Food Agric. 2021, 101 (8), 3225−3236.

(264) Bai, J.; Mujumdar, A. S.; Xiao, H. Ethical and strategic challenges of AI weapons: A call for global action. Int. J. Agricultural Biological Eng. 2024, 17 (5), 293−294.
