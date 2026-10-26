# Full text — shi-2026-ai-enzyme-engineering

Source file: `09 structural to de novo.pdf`. Page markers give the 1-based PDF page index. Built by `tools/extract.py` from the PDF text layer (PyMuPDF 1.28.2), then checked and corrected by hand against renders (see audit.md). Removed: running headers, footers and margin stamps listed in the audit. Tables are not re-typed here; each caption points to its file.

<!-- page 1 | read_via: text-layer -->

### Artificial Intelligence-Driven Enzyme Engineering from Structural Prediction to De Novo Design

Hongling Shi, Xueyang Bai, Fangyuan Tian, Yangwan Li, Dandan Li, Lunguang Yao, Chuang Xue, and Cunduo Tang*

Cite This: J. Agric. Food Chem. 2026, 74, 9975−9990 Read Online

ACCESS Metrics & More Article Recommendations

ABSTRACT: The rapid maturation of artificial intelligence (AI) has catalyzed a fundamental transition in biocatalysis, moving from structural analysis toward the prescriptive design of bespoke enzymes. This review synthesizes this AI-driven revolution, evaluating breakthroughs like AlphaFold2 and CLEAN that now bridge sequences with catalytic properties, including kinetic parameters and substrate specificity. We critically compare rational design strategies, contrasting evolutionary-guided redesign with the emerging generative de novo paradigm, where diffusion models and protein language models (PLMs) explore uncharacterized sequence space. By dissecting algorithms such as Graph Neural Networks and Transformers, we illustrate their role in deciphering protein chemistry’s linguistic “grammar”. Grounded in industrial cases, we demonstrate how AI overcomes bottlenecks like the stability−activity trade-off. Finally, we delineate the trajectory toward autonomous biofoundries and virtual cell modeling, envisioning engineered biocatalysts systematically integrated into complex metabolic networks—providing a roadmap for next-generation computational enzymology. KEYWORDS: AI in biocatalysis, enzyme engineering, de novo enzyme design, protein language models, industrial biocatalysis

#### 1. INTRODUCTION

Enzymes, as the sophisticated biological catalysts of nature, govern nearly all biochemical transformations required for life with extraordinary catalytic proficiency and specificity. The fundamental tenet of enzymology, that “structure determines function”, posits that the precise spatial arrangement of amino acids within a three-dimensional (3D) scaffold creates a unique catalytic microenvironment.1 This environment lowers activation energy barriers through mechanisms such as transition state stabilization, substrate orientation, and acid−base catalysis. In the modern industrial landscape, enzymes have become the pivotal components of synthetic biology, facilitating the sustainable synthesis of high-value pharmaceuticals, the upcycling of plastic waste, and the efficient utilization of CO2 resources to mitigate climate change.2,3

Despite their industrial potential, naturally occurring enzymes frequently exhibit limitations when transitioned from physiological environments to rigorous industrial settings. Challenges such as poor thermostability, narrow pH adaptability, and limited tolerance toward non-natural substrates often hinder their widespread application.4 To address these limitations, researchers have historically relied on protein engineering, primarily through the paradigm of directed evolution (DE). This iterative “design-test-learn” cycle mimics natural selection by performing random mutagenesis and high-throughput screening to identify variants with improved traits.5

However, the efficacy of traditional directed evolution is fundamentally constrained by the “curse of dimensionality”. For a typical protein composed of 200 amino acid residues, the potential sequence space is 20²⁰⁰, a number that exceeds the estimated number of atoms in the observable universe. Natural evolution and laboratory-based DE have sampled only an infinitesimal fraction of this space.6 Traditional methods often involve a massive consumptive force, where the cost of experimental characterization increases linearly or exponentially with the desired level of optimization, leading to diminishing returns in catalytic efficiency and selectivity. Furthermore, DE is inherently reactive rather than proactive; it optimizes existing scaffolds but rarely identifies entirely novel structural solutions for challenging chemical transformations.7

The emergence of artificial intelligence (AI), specifically machine learning (ML) and deep learning (DL), has initiated a paradigm shift from a stochastic search of sequence space to a data-driven, predictive, and generative approach. AI’s core advantage lies in its ability to reveal complex, nonlinear relationships within high-dimensional biological data-patterns that are often invisible to classical physics-based models or simple statistical analyses.8 This significantly advance is powered by the exponential growth of genomic and proteomic databases, coupled with breakthroughs in hardware acceleration and algorithmic architectures.

© 2026 American Chemical Society

Received: January 31, 2026 Revised: March 15, 2026 Accepted: March 17, 2026 Published: March 18, 2026

<!-- page 2 | read_via: text-layer -->

> **Figure 1.** AI in enzyme engineering: from prediction to design. → `figures/fig-1.md`

In the predictive domain, AI has transformed our ability to perform structure elucidation and functional annotation. The introduction of AlphaFold2 and its subsequent iterations has allowed for the prediction of protein structures from sequence alone with atomic-level accuracy, bridging the decade-long structural coverage gap.9 Similarly, RoseTTAFold2 provides a robust framework for modeling complex protein assemblies and dynamic states.10 These tools enable researchers to identify hotspot residues and analyze the conformational dynamics of substrate-binding pockets in silico, significantly reducing the experimental burden of protein engineering.11

Beyond prediction, the field is rapidly moving toward De Novo Design, or “bottom-up” engineering. This involves the active creation of novel protein scaffolds and catalytic sites independent of natural templates.12 Generative models, such as RFdiffusion, utilize denoising diffusion probabilistic networks to sample viable protein backbones tailored to specific functional requirements.13 Following backbone generation, tools like ProteinMPNN allow for the rapid design of amino acid sequences that satisfy these structural constraints with high success rates in experimental folding.14 This transition from modifying nature to programming it marks the birth of programmable protein catalysis, where enzymes can be designed to catalyze nonbiological reactions or operate under extreme industrial conditions.7

Industrial viability fundamentally hinges on operational robustness under extreme stressors. Enhancing multiparametric stability—including thermal, halo, and solvent resistance—requires a deep understanding of molecular determinants [ref A]. Contemporary AI-assisted methodologies, such as structure-guided mutational profiling and molecular dynamics, facilitate the rational reinforcement of protein scaffolds, ensuring they withstand the harsh conditions prevalent in bioenergy and pharmaceutical sectors.

Industrial viability fundamentally hinges on operational robustness under extreme stressors. Enhancing multiparametric stability (thermal, solvent resistance) requires a deep understanding of molecular determinants.15 Contemporary AI-assisted methodologies, such as structure-guided mutational profiling and molecular dynamics, facilitate the rational reinforcement of protein scaffolds for harsh industrial environments. Beyond thermal resilience, catalysts must maintain fidelity within complex matrices, such as the efficient biotransformation of recalcitrant xenobiotics by cytochrome P450 systems.16 Integrating AI-driven design with these molecular insights is essential for developing resilient, next-generation biocatalysts for large-scale, sustainable applications.

Despite this rapid progress, significant challenges remain that prevent the full realization of AI-driven enzyme engineering. A critical issue is the sequence-function gap: while we can predict structure with high fidelity, translating that structure into precise predictions of catalytic activity (kcat) or substrate specificity remains difficult due to the dynamic and transient nature of transition states.17 Furthermore, many AI models operate as “black boxes”, providing accurate predictions without offering a clear mechanistic understanding of why a specific mutation improves performance.18 This lack of interpretability remains a point of contention between computational designers and traditional enzymologists.

There is also a growing debate regarding the generalization capabilities of models trained on natural protein data. Since the natural protein universe is a product of evolutionary selection, AI models may inherit “evolutionary biases”, making them less effective at designing proteins that occupy the vast, unexplored uncharacterized sequence space.19 Moreover, the reliance on high-quality, labeled experimental data creates a bottleneck, as the speed of experimental characterization lags behind the speed of AI-driven generation.20

This review aims to systematically explore the current state of AI in enzyme engineering, adhering to a logical trajectory from structural prediction to functional design (Figure 1). We will first examine AI’s predictive capabilities in structural analysis, kinetic parameter estimation, and functional annotation. Subsequently, we will transition to design capabilities, comparing strategies for Redesign (optimization of existing scaffolds) and De Novo Design (creation from scratch). Following this, we will dissect the core algorithms and computational tools that underpin these advancements. Finally, we will synthesize the current challenges and opportunities, offering a perspective on how multimodal data integration and automated biofoundries will shape the future of biocatalysis.

<!-- page 3 | read_via: text-layer -->

> **Figure 2.** AI-driven enzyme analysis: from sequence to dynamic function and application. → `figures/fig-2.md`

#### 2. AI IN ENZYME STRUCTURAL ANALYSIS AND FUNCTIONAL PREDICTION

The rapid expansion of the protein sequence universe, driven by high-throughput sequencing technologies, has created an unprecedented gap between known sequences and their characterized structures and functions. Artificial Intelligence (AI) has emerged as the definitive bridge for this divide, evolving from simple statistical methods to sophisticated deep learning (DL) architectures that can model the intricate logic of protein biology.17 This section delineates the current status of AI-driven predictive capabilities in enzyme engineering, categorized by structural elucidation, kinetic modeling, and functional annotation (Figure 2).

#### 2.1. Enzyme Structural Analysis: From Homology to Atomic-Level Accuracy

The structural configuration of an enzyme is the primary determinant of its catalytic mechanism. For decades, structural biology relied on experimental methods like X-ray crystallography or homology modeling based on close templates. However, the introduction of Rosetta transformed this field by using deep residual networks to predict interresidue orientations and distances from coevolutionary data, significantly improving the accuracy of de novo structure prediction.21

The true paradigm shift occurred with AlphaFold2, which achieved atomic-level accuracy by integrating evolutionary information and physical constraints through an end-to-end attention-based architecture.9 This was followed by RoseTTAFold2, which optimized the multitrack network architecture for simultaneous modeling of protein sequences, distances, and 3D coordinates, offering superior computational efficiency for large-scale structural analysis.10 In the context of industrial enzymes, these tools allow for the high-fidelity modeling of uncharacterized enzymes found in metagenomic databases, such as unspecific peroxygenases (UPOs), where AlphaFold2 has demonstrated high consistency with experimental X-ray structures.22

Beyond static structures, AI is now utilized to predict protein assemblies. AlphaFold-Multimer has proven effective in predicting cross-kingdom interactions, such as those at the plant−pathogen interface, identifying novel inhibitors that obstruct the active sites of defense-related hydrolases.23 This structural clarity provides the necessary foundation for identifying mutation hotspots and understanding the structure−function relationship in complex biocatalytic systems.

#### 2.2. Kinetic Parameters and Catalytic Proficiency

Predicting the turnover number (kcat) and Michaelis constant (Km) is critical for metabolic engineering and the selection of high-performance biocatalysts. Historically, kinetic data were sparse and inconsistent due to varying experimental conditions. Machine learning models, however, can now reveal structural correlates of catalytic turnover by integrating biochemical data with protein structural features.24

A prominent advancement in this domain is DLKcat, a DL framework that predicts kcat values for metabolic enzymes from any organism using substrate structures and protein sequences as inputs.25 DLKcat has been utilized to parametrize enzyme-constrained genome-scale metabolic models, explaining phenotypic differences across hundreds of species. Similarly, PreKcat utilizes a deep learning approach to achieve high-accuracy predictions of turnover numbers, facilitating the mining of novel Tyrosine ammonia lyases (RgTALs) with significantly higher activity than known wild-types.26 These predictive tools empower researchers to bypass the labor-intensive initial screening of enzyme libraries, focusing resources on candidates with the highest catalytic proficiency. While structural prediction has been largely mastered by models like AlphaFold, the prediction of enzyme kinetic parameters remains hindered by a profound “data desert”, where the volume of experimentally validated functional labels is several orders of magnitude smaller than known sequence data. To circumvent this data scarcity, modern AI frameworks have pivoted from strictly supervised learning to a “Pre-training & Knowledge Transfer” paradigm. By employing self-supervised learning on massive unlabeled data sets, protein language models (PLMs) such as ESM-3 or ProtTrans capture deep evolutionary constraints and physicochemical “grammars” embedded within sequences. This high-dimensional semantic <!-- page 4 continues this paragraph | read_via: text-layer --> embedding enables models to infer functional perturbations via zero-shot prediction or substrate-specific transfer learning with minimal labeled input. Furthermore, the integration of multimodal data—combining 3D structural coordinates with sequence features—significantly enhances the model’s generalizability across “non-model” enzymes prevalent in agricultural and food biotechnology, allowing for robust catalytic inference from sparse and heterogeneous experimental data sets.

<!-- page 4 | read_via: text-layer -->

#### 2.3. Substrate Binding Pocket and Conformational Dynamics

The substrate-binding pocket is the most critical structural feature of an enzyme, as its geometry and physicochemical properties dictate specificity and selectivity. Advanced AI tools now offer detailed analysis of pocket dynamics during catalytic cycles. CavityPlus provides an integrated platform for comprehensive protein cavity detection, utilizing the CAVITY program to identify potential binding sites and allosteric regulatory sites.27

Recognizing that protein pockets are dynamic, AlphaTraj introduces a subpocket-based analysis approach. It examines pocket correlation, stability, and survival time during kinetic relaxation, allowing for the identification of conformational transitions that are vital for substrate entry and product release.28 Furthermore, specialized models like AF2BIND leverage the internal pair representation of AlphaFold2 to predict ligand-binding sites even in the absence of a cocrystallized small molecule.29 For peptide−protein interactions, PepNN employs reciprocal attention mechanisms to simultaneously update peptide and protein residue encodings, enabling the identification of novel peptide binding sites with high precision.30

In the context of Cytochrome P450 engineering, AI has been used to study the selective N-oxidation of heterocycles. By investigating hotspot residues (e.g., F87, A264) through structure-guided design, researchers have mapped how pocket geometry regulates regioselectivity.31 Furthermore, cross-attention GNNs have been deployed to predict enzyme specificity toward diverse chemical libraries, capturing the nonlinear interaction between the active-site microenvironment and substrate chemical groups.32

#### 2.4. Enzyme Functional Annotation: Beyond Homology Searching

Accurate functional annotation is essential for harnessing the diversity of natural enzymes. Traditional methods like BLASTp often fail when sequence identity is low or when enzymes exhibit catalytic promiscuity. The CLEAN (Contrastive Learning-enabled Enzyme Annotation) algorithm addresses this by using a contrastive learning framework to embed enzymes into a functional space where enzymes with the same Enzyme Commission (EC) numbers are clustered together.33 CLEAN has demonstrated superior accuracy in annotating understudied enzymes and identifying promiscuous activities that traditional sequence alignment would miss.

In addition to EC numbers, hierarchical deep learning models have been developed for predicting Gene Ontology (GO) annotations. By integrating protein knowledge with sequence information, these models can accurately predict biological processes and molecular functions, even for proteins with limited homology to characterized sequences.34 For specific enzyme families, such as glycosyltransferases, the GT-Predict model couples physicochemical features with isozyme-recognition patterns to enable functional annotation and activity prediction across the entire superfamily.35 More recently, cross-attention graph neural networks have been applied to predict enzyme specificity toward diverse substrates, revealing the complex interactions between enzyme active sites and substrate structures.32

#### 2.5. Other Physicochemical Properties and Collaborative Prediction

Enzyme engineering often requires the simultaneous optimization of multiple properties, such as thermostability, solubility, and pH adaptability. AI models like iCASE utilize structure-based supervised machine learning to predict enzyme fitness and thermostability, demonstrating that adaptive evolution is often driven by structural response mechanisms among variants.36 For industrial applications, achieving a trade-off between pH adaptability and activity is a major challenge. AI-assisted analysis of surface charge and flexible regions has led to the design of enzymes that maintain high activity across varying pH levels.4

AI-driven thermostability prediction is increasingly enhanced by integrating features across multiple protein hierarchies, from nucleotide sequences to tertiary structures. Systematic machine learning (ML) evaluations—utilizing architectures like SVMs and ANNs—demonstrate that amino acid composition often serves as a more robust predictor than structural or genomic data alone, with optimized models achieving accuracies of 91%.37 Structural ML analysis reveals precise stability thresholds, including a requirement for main chain-main chain hydrogen bonds exceeding 3.773% and enhanced aromatic−aromatic interactions. By linking sequence-level features to these structural determinants, AI facilitates a transition from stochastic mutagenesis toward a guided, structural-stability-linked design paradigm. Such AI-driven predictive frameworks are being increasingly integrated into broader next-generation enzyme engineering strategies to achieve systematic enhancements in key industrial properties, including thermostability and catalytic efficiency.38

Furthermore, recent research has focused on the collaborative improvement of stability and activity. For instance, the redesign of carbonyl reductase based on the modification of transition zones between flexible and rigid regions led to a variant with both enhanced thermal stability and catalytic activity for the synthesis of pharmaceutical intermediates.39 AI-driven molecular property prediction models like FP-GNN, which combine molecular graphs and fingerprints, further extend this capability to predicting the behavior of enzymes in the presence of various chemical additives or industrial buffers.40

#### 2.6. Summary of Predictive Trends

The current state of AI-driven predictive enzymology is characterized by a move toward multimodality and dynamic realism. We are no longer limited to asking what an enzyme looks like; we can now predict how it moves, how fast it catalyzes, and what substrates it prefers. The integration of protein language models (PLMs) with structural GNNs has provided a “dual-view” of enzyme biology-capturing both the evolutionary “grammar” of sequences and the geometric “syntax” of active sites.41 As these models continue to incorporate higher-order interactions and environmental variables, the boundary between in silico prediction and in vitro characterization will continue to blur, setting the stage for fully automated enzyme discovery.

<!-- page 5 | read_via: text-layer -->

> **Figure 3.** AI-based rational enzyme design: navigating the fitness landscape. → `figures/fig-3.md`

#### 3. AI-BASED RATIONAL ENZYME DESIGN

The transition from descriptive structural biology to prescriptive enzyme engineering marks the current Frontier of biocatalysis. While traditional methods like directed evolution (DE) have yielded significant successes, they remain constrained by the need for massive experimental screening and the inability to escape natural structural paradigms.6 AI-driven rational design offers a “bottom-up” alternative, enabling the precise manipulation of enzyme scaffolds. This section explores two primary trajectories: the Redesign of existing natural scaffolds to enhance specific traits and the De Novo Design of entirely novel biocatalysts independent of natural templates (Figure 3).12

#### 3.1. Redesign: Optimization of Existing Scaffolds

Redesign focuses on the iterative improvement of natural enzymes to meet industrial requirements, often targeting the ubiquitous stability−activity trade-off. In natural evolution, increased protein robustness frequently comes at the cost of catalytic turnover, as rigid structures may impede the conformational flexibility required for transition-state stabilization.36

##### 3.1.1. Overcoming the Stability−Activity Trade-off

A landmark strategy in this domain is the iCASE (isothermal compressibility-assisted dynamic squeezing index perturbation engineering) approach. iCASE constructs hierarchical modular networks to predict enzyme fitness by simulating the structural response mechanisms under environmental stress.36 By analyzing isothermal compressibility, researchers can identify residues that contribute to a “dynamic squeezing” effect, allowing for the simultaneous improvement of thermostability and activity. This was validated across diverse enzyme classes, including glycoside hydrolases and lipases, proving its universality as a machine learning-guided tool for industrial enzyme tailoring.

Similarly, the Dynamic Cross-correlation Network Analysis (DCCNA) strategy has been employed to engineer Halide Methyltransferases (BxHMT). By identifying distal mutation sites that are dynamically coupled to the active site, DCCNA enables the modification of catalytic proficiency without disrupting the core structural integrity.42 This approach highlights the importance of allosteric regulation and long-range epistatic interactions in enzyme redesign.

##### 3.1.2. Engineering Flexible Regions and Conformational States

The rigidification of flexible regions-typically solvent-exposed loops or N/C-termini is a common tactic for enhancing thermal robustness. Molecular dynamics (MD) simulations are often used to identify regions with high B-factors or root-mean-square fluctuation (RMSF) values.43 For example, the thermostability of Aspergillus niger xylanase was significantly improved by modifying four highly flexible regions identified through MD, resulting in mutants that retained over 80% activity at 90 °C.44

A novel concept in this area is flexible region shifting. In the engineering of Nattokinase, researchers discovered that shifting the location of flexible loops, rather than merely rigidifying them, could maintain global flexibility while enhancing local stability.45 This “dynamic compensation” mechanism provides a new perspective on how AI can guide the design of enzymes that remain active at high temperatures without becoming catalytically “dead” due to excessive rigidity. AI-guided engineering of flexible regions significantly bolsters multiparametric stability, including thermostability and mechanical resilience, which is essential for sustained catalytic performance in demanding industrial bioprocesses.15 These robust biocatalysts facilitate sustainable transformations in sectors such as textile processing and waste management, effectively replacing harsh chemicals with eco-friendly enzymatic alternatives.46

##### 3.1.3. Evolutionary Insights: Consensus and Ancestral Design

Evolutionary history provides a blueprint for robustness. Consensus sequence design identifies conserved residues across protein families, assuming that high-frequency residues contribute more to structural stability.47 When combined with ancestral sequence reconstruction (ASR), <!-- page 6 continues this paragraph | read_via: text-layer --> researchers can “resurrect” highly stable ancestral versions of modern enzymes. In the case of D-amino acid oxidase (DAAO), ASR revealed that certain ancestral mutations were naturally conserved for stability, allowing for the design of a variant with a significant increase in both half-life and Tm.48

<!-- page 6 | read_via: text-layer -->

#### 3.2. De Novo Design: from Template-Free Generation to Functional Precision

While redesign optimizes what already exists, De Novo Design aims to create biocatalysts for any desired chemical reaction, potentially expanding the “biocatalytic repertoire” beyond the limits of natural evolution. This paradigm shift is driven by generative models that can explore the dark matter of protein sequence space.

##### 3.2.1. Diffusion Models and the Rise of Generative Design

The emergence of Diffusion Models has revolutionized the generation of protein backbones. RFdiffusion leverages a denoising diffusion probabilistic model to generate structures that satisfy complex functional constraints, such as binding to a specific target or scaffolding a catalytic motif.13 Unlike previous hallucination-based methods, RFdiffusion can generate highly diverse and experimentally foldable scaffolds in a single forward pass.

To complement backbone generation, ProteinMPNN serves as a robust sequence-design tool. By treating protein residues as nodes in a graph and using message-passing neural networks, ProteinMPNN can predict sequences that maximize the stability of a given backbone.14 Experimental validation has shown that ProteinMPNN-designed sequences exhibit far higher success rates in folding and expression compared to traditional physics-based models like Rosetta.49

##### 3.2.2. Scaffolding and Inpainting for Functional Site Placement

A core challenge in de novo design is placing a delicate catalytic site into a stable protein. Scaffolding involves surrounding functional residues with a structural support system.50 The inpainting method allows for the generation of missing structural segments around a fixed functional motif by fine-tuning the RoseTTAFold network. This was successfully used to design receptor traps and immunogens where the relative orientation of key residues was preserved with subangstrom precision.50

For enzymes, this progress culminated in the design of artificial luciferases through family wide hallucination.51 By generating thousands of structures with diverse pocket shapes, researchers were able to find an idealized scaffold that perfectly matched a synthetic luciferin substrate. The resulting enzyme displayed high specificity and catalytic activity, demonstrating that AI can create de novo enzymes with “native-like” performance.51

##### 3.2.3. Expanding Sequence Space with Generative Adversarial Networks

Beyond diffusion models, generative adversarial networks (GANs) offer a different approach to sequence expansion. ProteinGAN learns the multidimensional amino-acid sequence space and generates variants that are far from natural sequences but maintain similar physical properties.52 When applied to malate dehydrogenase (MDH), ProteinGAN generated active variants with nearly 100 mutations relative to the closest natural homologue, effectively simulating millions of years of evolution in a single computational step.52

#### 3.3. Comparative Analysis: Redesign vs De Novo Design

The choice between redesign and de novo design depends on the target reaction and the desired degree of innovation. Lauko et al. compare redesigning a natural scaffold to “buying a suit from a thrift store”, where the fit is rarely perfect, whereas de novo design acts as “bespoke tailoring”, creating a structure specifically for a complex transition state.53 The divergence between redesign and de novo design were summarized in Table 1.

> **Table 1.** Divergence between Redesign and De Novo Design → `tables/table-1.md`

Despite the precision of de novo design, natural enzymes still generally outperform artificial ones in terms of kcat and Km. This suggests that while AI can design the “ideal” geometry, the subtle preorganization of the active site and the second-shell residue effects are difficult to capture fully.7 Consequently, a hybrid approach is emerging: using de novo methods to create the “starting point” scaffold and then applying AI-guided DE (e.g., EVOLVEpro) to reach industrial-grade performance.54

Recent automated workflows like Generative Redesign in Artificial Computational Enzymology (GRACE) illustrate this integration by combining RFdiffusion, ProteinMPNN, and CLEAN to rapidly iterate through de novo designs and validate their functional classification in silico.55 Furthermore, de novo designed proteins are now being used for sophisticated applications like targeted protein degradation in E. coli through the GPlad system, showcasing the broader impact of AI design on synthetic biology.56 While de novo design platforms (e.g., RFdiffusion) achieve high success in generating foldable scaffolds (>60%), the frequency of attaining native-like catalytic efficiency remains substantially lower (<1−5%), necessitating postcomputational experimental directed evolution.

In conclusion, AI has democratized enzyme design. Whether through the surgical optimization of industrial lipases18 or the hallucination of entirely new serine hydrolases,53 these computational strategies are closing the gap between sequence and function, leading toward a future of fully programmable biocatalysis.

The future of enzyme engineering likely lies in a hybrid synthesis. De novo design will be used to generate the initial, idealized “scaffold seeds” for a target reaction. Subsequently, AI-guided in silico directed evolution, such as EVOLVEpro,54 will be employed to polish these artificial catalysts to industrial-grade efficiency.

Furthermore, the expansion of de novo design into targeted protein degradation (e.g., the GPlad system in E. coli) showcases that these designed proteins can act as sophisticated “molecular machines” rather than just isolated catalysts. As AI continues to bridge the gap between structure and function, <!-- page 7 continues this paragraph | read_via: text-layer --> the boundary between redesigning the old and designing the new will become increasingly blurred.

<!-- page 7 | read_via: text-layer -->

> **Table 2.** Comparative Analysis of AI-Driven and Computational Enzyme Engineering Cases → `tables/table-2.md`

#### 3.4. AI-Driven Multi-Objective Optimization in Industrial Biocatalysis

While generative strategies such as RFdiffusion and ProteinMPNN provide a robust framework for scaffold generation, the practical engineering of industrial enzymes necessitates a more granular, multiobjective approach. Industrial biocatalysis often demands the simultaneous optimization of catalytic efficiency, thermostability, and substrate specificity-traits that are frequently governed by complex epistatic interactions. Recent applications have demonstrated that combining machine learning (ML) with rational structural modification allows researchers to navigate these trade-offs with surgical precision. The comparative analysis of ai-driven and computational enzyme engineering cases was summarized in Table 2.

##### 3.4.1. Breaking the “Rigidity-Activity” Paradox: Dynamics-Driven Robustness

A historical dogma in enzyme engineering suggested that thermostability is best achieved through global rigidification. However, recent breakthroughs provide a sophisticated counter-narrative, viewing the enzyme as a dynamic system where entropy must be managed rather than simply suppressed.

Zhang et al. identified the boundary between rigid scaffolds and flexible loops−the transition zone-as the primary “weakest link” in Carbonyl Reductase (EaSDR6). By targeting this interface, they achieved a collaborative improvement where enhanced rigidity at anchor points stabilized the overall fold enhanced thermal robustness and catalytic efficiency without compromising the active site’s “breathing” motion required for the synthesis of the Vibegron intermediate.39

Luo et al. introduced a more radical engineering philosophy for Nattokinase. Instead of conventional rigidification, which often quenches activity, they utilized AI-guided simulations to shift the location of flexible regions. By relocating thermolabile points to protected areas of the scaffold, they maintained the global conformational entropy necessary for catalysis while protecting the fold from thermal denaturation. This resulted in a staggering 20.7-fold increase in half-life and a doubling of catalytic efficiency.45

Similarly, in the production of galactooligosaccharides (GOS), the engineering of beta-galactosidase through combined sequence alignment and flexible region modification led to significant gains in both hydrolytic and transglycosylation activity.57 AI-assisted attribute ranking models facilitate the precise identification of thermostabilizing mutations, as demonstrated by the engineering of Bacillus subtilis lipase for robust performance in industrial detergent formulations.66 These cases, along with the systematic targeting of highly flexible regions (HFRs) in xylanases,43,44 highlight AI’s ability to precisely locate and modify structural “hinges”.

##### 3.4.2. Enantioselectivity and Precision Geometry: The “Induced Fit” Design

When the objective shifts to stereoselectivity or substrate specificity, AI must move beyond global stability to model subangstrom movements within the substrate-binding pocket.

Geometric Pocket Reshaping: Huang et al. utilized structure-based semirational design to “reshape” the pocket of Ene-reductase <!-- page 8 continues this paragraph; the word Ene-reductase is broken across the break | read_via: text-layer --> (SeER). By creating a more “open” cavity through targeted deletions, they inverted the stereoselectivity for bulky cinnamic esters, achieving a 358-fold enhancement in kcat/ Km.58 This underscores AI’s role in optimizing spatial preorganization.

<!-- page 8 | read_via: text-layer -->

> **Table 3.** Comparison of Strategic Methodologies → `tables/table-3.md`

> **Figure 4.** AI algorithms and tools in enzyme engineering: from structure and sequence to generative design. → `figures/fig-4.md`

Conversely, Cao et al. employed coevolutionary analysis for alpha-Amine Transaminase (AtATA). By identifying residues that naturally covary with the active site, they optimized the electronic microenvironment and second-shell interactions. This “evolution-informed” design allowed them to break the trade-off between activity toward bulky substrates and structural stability, capturing interactions often missed by purely geometric models.60

##### 3.4.3. Simulating Industrial Stress: Environmental Mimicry

Industrial enzymes must perform under “unnatural” conditions. The use of isothermal compressibility perturbation by Zheng et al. to engineer Protein-glutaminase is a prime example of application-oriented design. By simulating the high-pressure environments of food processing in silico, they identified mutation sites in the “distal shell” that stabilized the active site under compressive force, leading to a 4.28-fold increase in specific activity.61

#### 3.5. Trends in AI-Driven Design: From Local Hotspots to Global Networks

The comparative analysis of these cases indicates a clear evolutionary trajectory in AI methodologies, characterized by three major transitions.

##### 3.5.1. From Local Residues to Dynamic Network Analysis

Early rational design focused on local flexibility identified via B-factors. However, the current trend, exemplified by the iCASE strategy36 and DCCNA,42 treats the enzyme as a dynamic communication network. These models identify distal mutations that act as “hubs” for allosteric signals, allowing for the reorganization of the protein’s internal network to improve efficiency without disrupting the core catalytic residues.

The shift from local hotspots to global network optimization—integrating protein topology and collective vibrational modes—has redefined enzyme performance ceilings by effectively bridging the gap between theoretical modeling and industrial demands. Unlike the incremental 2−5 °C Tm gains of traditional mutagenesis, AI-driven global redesign leverages multimodal data and graph neural networks (GNNs) to achieve 20−25 °C increases in a single cycle, while extending operational half-life up to 20-fold and improving catalytic efficiency by over 40-fold.15 This measurable industrial success is exemplified by the engineering of B. subtilis lipase, where an AI-based attribute ranking model coupled with ZnO nanoparticle immobilization shifted the thermal optimum from 35 to 60 °C and ensured exceptional robustness in surfactant-rich matrices.66 Similarly, GNN-based topological optimization of industrial xylanases achieved a 20 °C increase in thermal optima and a 42-fold improvement in catalytic efficiency for eco-friendly biobleaching processes.38

Collectively, these pipelines demonstrate how integrating in silico predictive frameworks with rigorous experimental and <!-- page 9 continues this paragraph | read_via: text-layer --> industrial validation addresses the high-performance requirements of modern biomanufacturing.

<!-- page 9 | read_via: text-layer -->

##### 3.5.2. Data-Informed Discovery vs Template-Based Design

Traditional template-based design is increasingly being supplemented by iterative ML-guided discovery. Norton-Baker et al. demonstrated this by discovering over 400 novel PET hydrolases from metagenomic diversity. Unlike traditional HMM/BLAST searches limited to known folds, their ML pipeline learned the “functional signatures” of plastic degradation, enabling the identification of enzymes with entirely different architectures that perform the same chemistry.59 The comparisons of strategic methodologies were shown in Table 3.

##### 3.5.3. The Rise of “Creative” Surgical Engineering

The ultimate consensus across these cases is that AI has evolved from a simple “filtering” tool into a “creative” engine. By rigidifying the N-terminus of xylanases or redesigning the substrate channel in nitrilases,62 AI enables a surgical approach to the stability−activity trade-off.

The future trend is clearly leaning toward multimodal integration. By combining structural dynamics, evolutionary history (ASR/Consensus), and protein language model (PLM)-derived semantic features, researchers are now capable of creating biocatalysts that are both industrially robust and catalytically superior. This strategic synthesis marks the transition from modifying what nature provided to actively programming the future of biocatalysis.

#### 4. REPRESENTATIVE AI ALGORITHMS AND TOOLS IN ENZYME ENGINEERING

The rapid evolution of enzyme engineering is fundamentally underpinned by the “Algorithmic Revolution”, transitioning from classical physics-based simulations-which were computationally expensive and often struggled with the vast complexity of protein dynamics-to data-driven deep learning (DL) architectures. These models excel at extracting high-dimensional patterns from the “big data” of genomics and proteomics.8 This section provides a technical dissection of representative AI algorithms, categorized by their architectural paradigms and their specific roles in the enzyme design-build-test-learn cycle. The representative AI algorithms and tools in enzyme engineering were shown in Figure 4.

#### 4.1. GNNs for Structural and Property Prediction

Proteins are inherently topological graphs, where amino acids represent nodes and their spatial or chemical interactions represent edges. GNNs are uniquely suited for this data modality as they maintain permutation invariance, ensuring that the model’s output remains consistent regardless of how the atoms are indexed.40

A prime example is FP-GNN, which simultaneously learns from molecular graphs and fingerprints to enhance the accuracy of molecular property prediction.40 In enzyme engineering, GNNs are instrumental in modeling the active site microenvironment. For instance, DLKcat utilizes a GNN-based architecture to encode substrate structures, which are then integrated with protein sequence features via a convolutional neural network (CNN) to predict turnover numbers (kcat).25 Similarly, enzyme specificity prediction has been significantly advanced by cross-attention graph neural networks, which explicitly model the interaction between the enzyme’s 3D pocket and the substrate’s chemical groups.32

#### 4.2. PLMs and Attention Mechanisms

The “sequence-as-language” analogy has led to the adaptation of Transformer architectures for biological data. PLMs treat amino acid sequences as “sentences” and individual residues as “words”, using self-attention mechanisms to capture long-range dependencies-essential for understanding how distal mutations affect the catalytic center.41

Milestone models such as ESM3 and Evo have pushed the boundaries of this paradigm. ESM3 is a multimodal generative language model that reasons over sequence, structure, and function simultaneously, capable of simulating 500 million years of evolution to generate bright fluorescent proteins with low sequence identity to known templates.67 Evo extends this to the genome scale, using a long-context convolutional architecture to model the interplay between DNA, RNA, and proteins.68 For specific engineering tasks, EVOLVEpro utilizes PLMs to perform rapid in silico directed evolution, nominating high-fitness variants by navigating the complex fitness landscape of enzymes like T7 RNA polymerase.54

#### 4.3. Generative Models: GANs and Diffusion Probabilistic Models

Generative AI allows researchers to move beyond screening natural libraries toward “active creation”. Two primary architectures dominate this space: generative adversarial networks (GANs) and Diffusion Models.

ProteinGAN employs a self-attention-based GAN to learn the diversity of natural protein sequences. By playing a “minimax game” between a generator and a discriminator, it creates new, highly diverse sequence variants that maintain the physical properties required for folding.52

Diffusion Models represent the current state-of-the-art for backbone generation. RFdiffusion works by gradually removing noise from a disordered distribution of residues to converge on a stable protein structure.13 SCUBA-D (SCUBA-diffusion) further refines this by incorporating adversarial losses to minimize data-out-of-distribution errors, enabling the generation of novel folds not observed in nature.69

#### 4.4. Contrastive Learning for Functional Annotation

A major challenge in enzyme engineering is the accurate assignment of Enzyme Commission (EC) numbers to uncharacterized sequences. Traditional BLAST-based methods rely on global similarity, which often fails for enzymes with catalytic promiscuity. The CLEAN (Contrastive Learning-enabled Enzyme Annotation) algorithm utilizes triplet loss to ensure that enzymes with the same function are closer in the embedding space than those with different functions.33 This contrastive framework allows CLEAN to correct mislabeled enzymes in databases and identify secondary activities in multifunctional catalysts.

#### 4.5. Integrated Engineering Workflows

Modern enzyme engineering projects often combine several of the aforementioned tools into automated pipelines. The GRACE (Generative Redesign in Artificial Computational Enzymology) workflow exemplifies this integration: it uses RFdiffusion for backbone generation, ProteinMPNN for sequence design, and CLEAN for functional verification, followed by molecular dynamics (MD) simulations to assess stability.55 Similarly, the iCASE strategy provides a machine learning-guided framework for tailoring industrial enzymes, using structure-based supervised learning to balance activity <!-- page 10 continues this paragraph | read_via: text-layer --> and stability.36 Representative AI algorithms and tools in enzyme engineering were summarized in Table 4.

#### 4.6. Comparative Analysis and Future Outlook of Algorithms

The trajectory of AI algorithms in enzyme engineering shows a clear trend toward multimodality and higher-order complexity. While early models focused on single tasks-such as 1D sequence-to-function mapping-current Frontier models like ESM3 integrate 1D (sequence), 2D (residue contacts), and 3D (structure) data into unified frameworks.67

<!-- page 10 | read_via: text-layer -->

> **Table 4.** Summary of Representative AI Algorithms and Tools in Enzyme Engineering → `tables/table-4.md`

However, a critical evaluation of these algorithms reveals that their success is still highly dependent on the quality of the training data. Johnson et al. benchmarked multiple generative models and found that while they can produce diverse sequences, a rigorous computational filter-integrating metrics like pLDDT (predicted Local Distance Difference Test) and solubility scores-is essential to increase the experimental success rate.19

To provide a clear roadmap for selecting appropriate computational tools, we have synthesized the quantitative performance metrics of the aforementioned architectures in Table 5. The quantitative benchmarks synthesized in Table 5 reveal a stratified landscape of AI capabilities in enzyme engineering, characterized by a profound decoupling between structural accuracy and functional realization. Currently, AI architectures have achieved substantial maturity in “structural tasks”, such as fold prediction (AlphaFold2/3) and backbone generation (RFdiffusion), where computational metrics (pLDDT > 90) and experimental folding success rates (30−80%) are consistently high. This progress indicates that the “physics of folding” is increasingly well-captured by deep learning frameworks. However, a pronounced “performance ceiling” persists in “functional tasks”, particularly in the de novo design of catalytic activity and the precise prediction of kinetic parameters (kcat, Km). While sequence-to-function models like CLEAN and DLKcat demonstrate impressive correlation coefficients (r: 0.71−0.86) on curated data sets, their experimental hit rates for designing novel, high-efficiency catalysts remain notably low (often <5%). This discrepancy underscores the inherent difficulty in modeling the dynamic nuances of the transition state, the subtle flexibility of active site loops, and the influence of the local microenvironment—factors that go beyond static structural coordinates. For the agricultural and food biotechnology sectors, these results suggest that while AI can now reliably “scaffold” a potential enzyme, the transition from in silico folding to in vitro catalysis still requires extensive experimental directed evolution. Bridging this “functional gap” will necessitate the next generation of environment-aware models that integrate molecular dynamics with physics-informed neural networks to account for nonideal industrial conditions (e.g., matrix effects, pH fluctuations, and thermal stress) as highlighted in our earlier discussion of complex matrices.

The next generation of algorithms is expected to move toward interpretable AI. As highlighted by Ge et al., “Clear-Box” machine learning models that provide mechanistic explanations for mutation effects are becoming essential for industrial applications, where understanding the structure− function relationship is just as important as the final optimized variant.18 This transition will likely involve the integration of AI with reinforcement learning (RL), as seen in the top-down design of protein architectures,71 allowing the model to “learn” from the successes and failures of iterative design cycles.

The implementation of large-scale Transformer and diffusion models in enzyme engineering presents a duality of computational demands: the prohibitive cost of training versus the increasing democratization of inference. For most biocatalysis laboratories, the primary concern is the feasibility of running pretrained models on local or accessible hardware. Structural prediction and de novo design tasks are primarily GPU-bound, with Video RAM (VRAM) serving as the critical bottleneck. For instance, running AlphaFold2 or ESM-3 on a medium-sized protein (e.g., 400 amino acids) typically requires a high-end consumer GPU (e.g., NVIDIA RTX 3090/4090 with 24 GB VRAM). However, the rise of Cloud-based platforms has effectively lowered the barrier to entry, allowing researchers to execute complex diffusion trajectories for RFdiffusion without local high-performance computing (HPC) infrastructure. Furthermore, techniques such as model quantization and knowledge distillation are beginning to reduce the memory footprint of these ″heavy″ architectures, signaling a trend toward more sustainable and accessible AI-driven biocatalysis.

#### 5. CHALLENGES AND OPPORTUNITIES

The integration of Artificial Intelligence (AI) into enzyme engineering has undoubtedly accelerated the discovery and optimization of biocatalysts. However, as the field transitions from a descriptive phase to a prescriptive one, several critical challenges have emerged that define the current technical Frontier. Simultaneously, these hurdles present unique <!-- page 11 continues this paragraph | read_via: text-layer --> opportunities for the development of the next generation of computational enzymology tools.

<!-- page 11 | read_via: text-layer -->

> **Table 5.** Quantitative Performance and Validation Metrics of Key AI Architectures in Enzyme Engineering → `tables/table-5.md`

#### 5.1. The Data Bottleneck and the “Sequence-Function” Gap

The primary constraint for almost all deep learning (DL) models remains the scarcity and quality of experimental data. While structural databases like the PDB have grown exponentially, high-quality, standardized functional data—specifically kinetic parameters (kcat, Km) and substrate specificity profiles-remain relatively sparse. Most generative models are trained on natural sequences, which represent a functionally selected subset of protein space. Consequently, models often struggle to predict the effects of mutations that fall outside the “evolutionary plausibility” boundaries. Johnson et al. demonstrated through large-scale experimental validation that current generative models still suffer from low success rates in terms of foldability and activity without rigorous computational filtering.19 To mitigate data scarcity, active learning (AL) frameworks have successfully streamlined experimental cycles, enabling the identification of high-performance variants, by screening less than 1% of the potential sequence space.38 Simultaneously, multimodal integration across different hierarchies, combining nucleotide, primary sequence, and structural descriptors, has significantly bolstered predictive robustness, achieving over 90% accuracy in discriminating thermophilic enzymes.37 These strategies demonstrate that iterative feedback and multidimensional feature engineering are critical for translating AI designs into measurable industrial gains under nonideal conditions.

Furthermore, the lack of “negative data”-experimental results where mutations led to a loss of function-limits the ability of models to learn the boundaries of protein fitness. This “data bias” often leads to models that are overfitted to natural sequences, hindering their generalization to non-natural substrates or extreme industrial environments.72 The opportunity here lies in the development of Active Learning frameworks, where AI models guide the selection of variants for experimental testing, iteratively incorporating both positive and negative results to refine the predictive landscape.

#### 5.2. Interpretability and “Clear-Box” Machine Learning

A persistent point of contention is the interpretability of high-parameter models. Traditional enzymologists often view AI as a “black box” that provides predictions without mechanistic insight. In industrial applications, understanding the causal relationship between a mutation and a specific trait (e.g., pH adaptability or solvent tolerance) is essential for regulatory compliance and downstream process optimization. Ge et al. highlighted the emerging need for “Clear-Box” machine learning models that provide transparent explanations for mutation effects, moving beyond simple accuracy to mechanistic understanding.18 This provides an opportunity to combine molecular dynamics (MD) simulations with AI, using the latter to identify key dynamic features that contribute to the stability−activity trade-off.36

#### 5.3. Opportunities in Multimodal and Large-Scale Modeling

Despite these challenges, the field is entering a new era of multimodal data integration. Models like ESM3 represent a significant milestone by simultaneously reasoning over sequence, structure, and function labels.67 This holistic approach allows for the generation of proteins that satisfy <!-- page 12 continues this paragraph | read_via: text-layer --> complex functional prompts, such as designing a pocket that activates a specific fluorophore while maintaining global thermostability. Furthermore, the expansion of modeling to the genomic scale with tools like Evo enables the design of not just individual enzymes, but entire metabolic pathways and regulatory circuits.68 The integration of AI with CRISPR-based technologies also opens new avenues for in vivo enzyme engineering and genome-scale selection.20

<!-- page 12 | read_via: text-layer -->

In industrial food processing and agricultural waste valorization, enzymes frequently operate within heterogeneous and harsh microenvironments characterized by extreme temperatures, fluctuating pH, high salinity, and nonaqueous solvents. Current AI models, predominantly trained on data reflecting standardized aqueous conditions, often exhibit limited generalizability when applied to these complex matrices. To address this gap, the field is shifting toward “Physics-Informed Machine Learning”, which integrates environmental stress features derived from molecular dynamics (MD) simulations into deep learning architectures. By incorporating environmental parameters—such as pH and ionic strength—as independent latent variables, models can be trained to recognize the protonation states of critical residues or solvation effects under nonideal conditions. Furthermore, the use of domain-specific data sets from extremophiles (e.g., thermophilic or halophilic enzymes) is emerging as a robust strategy to enhance the industrial resilience of designed catalysts. Moving beyond “physiological homeostasis” toward “complex industrial simulation” is essential for the precision design of the next generation of food biocatalysts, providing a strategic solution to mitigate performance degradation during industrial scale-up.

#### 5.4. Lightweight Architectures and Edge Integration in Biofoundries

The practical deployment of AI in autonomous biofoundries necessitates a shift toward lightweight architectures compatible with edge-based hardware. While large-scale models dominate in silico design, real-time control of bioreactors and on-site enzymatic sensing require energy-efficient CNN and LSTM frameworks.

Recent advancements in Very Large Scale Integration (VLSI) architectures offer a pathway to this integration. For instance, convolutional neural networks (CNNs) can be co-optimized using hardware offset binary coding (OBC) techniques, such as the COMET framework, which leverages bit-width asymmetry to enable deployment on low-power edge devices without sacrificing accuracy.73 Similarly, for sequential data processing in enzyme kinetics, long short-term memory (LSTM) networks can be significantly accelerated through Radix-r OBC schemes and pipelined distributed arithmetic (DA) architectures, which reduce the complexity of high-order matrix-vector multiplications.74,75

Furthermore, the integration of circulant and block-circulant matrices provides an effective strategy for network compression, allowing LSTMs to be implemented with minimized area and power footprints in portable VLSI systems.76 Coupled with digit-serial distributed arithmetic (DSDA), these unified approaches enhance the architectural efficiency of recurrent networks, making them suitable for real-time inference in resource-constrained biofoundry environments.77 By bridging the gap between hardware acceleration and lightweight AI, the next generation of biocatalysis platforms will move toward decentralized, responsive, and fully automated biological engineering.

#### 6. CONCLUSION AND FUTURE PERSPECTIVES

The synthesis of foundational and Frontier papers presented in this review illustrates that enzyme engineering is undergoing its most profound transformation since the advent of directed evolution. We have moved from a stochastic, experiment-heavy paradigm to a data-driven, programmable design era. AI has empowered researchers to navigate the astronomical sequence space with unprecedented precision, achieving structural prediction at the atomic level and generative design of novel catalytic functions.

#### 6.1. Technical Bottlenecks and Realistic Constraints

Despite the remarkable milestones achieved by AI in enzyme engineering, several formidable constraints must be acknowledged to provide a realistic outlook. A critical bottleneck in generative protein design is the “hallucination” effect, where AI models produce structurally plausible scaffolds that ultimately fail to fold or function in vitro.78 This discrepancy arises from an emphasis on geometric motifs rather than the underlying thermodynamic principles of protein folding, leading to a persistent gap between structural and functional success. While generative models like RFdiffusion demonstrate high structural foldability, the success rate for engineering de novo enzymes with industrially relevant catalytic activity remains low, as models often struggle to capture the intricate nuances of transition-state stabilization and long-range dynamic flexibility.13

To mitigate these hallucinations, modern pipelines are increasingly incorporating “discriminative gatekeepers”, such as pLDDT confidence metrics and ProteinMPNN scoring, to ensure sequence-structure compatibility.14 Furthermore, the integration of physics-based postprocessing (e.g., Molecular Dynamics or Rosetta Energy Functions) acts as a high-fidelity filter, effectively pruning nonviable designs before costly experimental validation. Addressing these “performance ceilings” by bridging generative creativity with such physical constraints is essential for overcoming data-driven biases and the “black-box” nature of complex networks. This transition is vital for evolving AI from a powerful predictive tool into a reliable, prescriptive design engine capable of operating in harsh industrial matrices.

#### 6.2. The Shift Toward Fully Programmable Catalysis

The ultimate goal of the field is the realization of fully programmable protein catalysis. As outlined by Lovelock et al., the integration of computational design with advanced protein engineering is gradually erasing the distinction between natural and artificial enzymes.7 The success of De Novo Design tools like RFdiffusion and ProteinMPNN suggests that we are approaching a future where enzymes can be “tailor-made” for any industrial chemical reaction, including those not found in nature.13

#### 6.3. Future Trends: Autonomous Orchestration and the Advent of the Virtual Cell

The subsequent decade of enzyme engineering is poised to be defined by two convergent paradigms: the transition from human-assisted laboratories to autonomous robotic biofoundries, and the shift from modeling proteins in isolation to simulating their function within the holistic context of a virtual cell.

##### 6.3.1. Autonomous Robotic Biofoundries and Closed-Loop Optimization

The integration of generative AI with sophisticated robotic platforms is catalyzing the emergence of <!-- page 13 continues this paragraph | read_via: text-layer --> autonomous biofoundries. These systems are designed to orchestrate a closed-loop “Design-Build-Test-Learn” (DBTL) cycle with minimal human intervention. By automating high-throughput phenotypic characterization, these foundries address the persistent “data scarcity” bottleneck, generating the massive, standardized data sets required to refine deep learning models beyond their current predictive limits.

<!-- page 13 | read_via: text-layer -->

In this autonomous framework, AI serves not only as a design tool but as a laboratory manager, utilizing Active Learning to prioritize experiments that maximize information gain. This shift exponentially reduces the temporal and resource-intensive nature of experimental validation, allowing for the rapid exploration of the “dark matter” of protein sequence space-regions that were previously inaccessible via conventional laboratory methods.

##### 6.3.2. AI-Powered Virtual Cells: Multiscale Intracellular Integration

The Frontier of biocatalysis lies in predicting the performance of an engineered enzyme within the stochastic and crowded environment of a living cell. Emerging multimodal foundation models, such as the 18-billion-parameter Evo architecture, represent a significant leap toward this goal. By modeling biological information across the whole-genome scale-integrating DNA, RNA, and protein sequences-these models allow for the design of biocatalysts that are functionally harmonized with the host’s metabolic flux and regulatory networks.

This systems-level approach is further exemplified by functional design systems like GPlad, which utilizes de novo designed proteins to guide targeted protein degradation within E. coli. Such advancements indicate that enzyme engineering is no longer an isolated discipline but is becoming a core component of cell-wide reprogramming. Future engineering efforts will likely focus on “programmable intracellular catalysis”, where bespoke enzymes are designed to operate as modular units within a fully simulated, AI-powered virtual cell emulator.

Virtual Cells are currently anchored in Enzyme-Constrained Genome-scale Metabolic Models (ecGEMs). By integrating kcat and enzyme abundance constraints, tools like DLKcat enable high-fidelity phenotypic predictions and “digital twin” simulations for nonmodel organisms. This allows for in silico metabolic flux mapping before any wet-lab experimentation, bridging the gap to whole-cell modeling. Autonomy is further practicalized by deploying lightweight architectures (CNNs/ LSTMs) on FPGA-based edge devices. Utilizing digit-serial distributed arithmetic (DSDA) and matrix compression, biofoundries can execute real-time, sensor-level monitoring and error correction. This decentralized intelligence minimizes Design-Build-Test-Learn (DBTL) cycle latency, transforming autonomy from a cloud-reliant concept into a hardware-efficient reality. Despite their transformative potential, high capital costs for automated workstations and the persistent “Design-Validation Gap” remain primary constraints. Furthermore, scalability from single-enzyme optimization to multi-enzyme metabolic networks is often hindered by context-dependency and metabolic flux complexity.

In conclusion, while hurdles such as data scarcity and model interpretability persist, the significantly advance brought by AI is irreversible. By rigidifying flexible regions to enhance stability, redesigning pockets for inverted stereoselectivity, and hallucinating entirely new serine hydrolases, researchers are no longer bound by the templates of natural evolution. The convergence of multimodal language models, high-fidelity structure prediction, and automated experimental validation promises a new era of sustainable biocatalysis, where the “designability” of an enzyme is limited only by our computational imagination.

#### ■AUTHOR INFORMATION

##### Corresponding Author

Cunduo Tang −Henan Provincial Engineering Research

Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China; orcid.org/0000-0003-0352-0805; Phone: +86-377-63513726; Email: tcd530@126.com; Fax: 86-377-63513726

##### Authors

Hongling Shi −Henan Provincial Engineering Research

Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China; School of Bioengineering, Dalian University of Technology, Dalian, Liaoning 116024, People’s Republic of China Xueyang Bai −Henan Provincial Engineering Research Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China Fangyuan Tian −Henan Provincial Engineering Research

Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China Yangwan Li −Henan Provincial Engineering Research Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China Dandan Li −Henan Provincial Engineering Research Center of

Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China; orcid.org/0000-0002-2100-4145 Lunguang Yao −Henan Provincial Engineering Research

Center of Insect Bio-reactor, College of Life Science, Nanyang Normal University, Nanyang, Henan 473061, People’s Republic of China Chuang Xue −School of Bioengineering, Dalian University of

Technology, Dalian, Liaoning 116024, People’s Republic of China; orcid.org/0000-0002-3856-8457

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.jafc.6c01781

##### Notes

The authors declare no competing financial interest.

#### ■ACKNOWLEDGMENTS

This work was supported by Natural Science Foundation Project of Henan Province (252300423631), the Project of key scientific research of universities in Henan Province (25B416003), the National Natural Science Foundation of China for Cultivation Fund of Nanyang Normal University (Grant No. 2025PY005 and 2025PY031).

## ■REFERENCES

(1) Tang, M. X.; Ge, F. Y.; Li, A.; Hu, L. Y.; Wang, C.; Tang, J. W.; Song, X. D.; Liu, X. Y.; Shi, H.; Tan, Z. B. Artificial intelligence-driven de Novo design of robust enzymes to enhance their performance. ACS Synth. Biol. 2025, 14 (11), 4178−4201.

<!-- page 14 | read_via: text-layer -->

(2) Xue, Y. Y.; Zhang, L. J.; Zheng, G. F. Recent advances in CO2 electroreduction driven by artificial intelligence and machine learning. Adv. Energy Mater. 2025, 15 (43), No. e03560.

(3) Shi, H.; Fu, M.; Zhang, T.; Zhang, X.; Yao, L.; Xue, C.; Tang, C. Rational design of formate dehydrogenase for enhanced thermal stability and catalytic activity in bioelectrocatalysis. J. Agric. Food Chem. 2024, 72, 23333−23344.

(4) Hu, Y.; Lv, Y.; Tang, H.; Wen, L.; Cheng, Y. H.; Xu, Z.; Zhang, T.; Wu, H. An overview of industrial enzyme engineering to achieve a ph adaptability-activity trade-off: current status and future perspectives. J. Agric. Food Chem. 2025, 73 (33), 20547−20562.

(5) Qu G, Z. T.; Jiang, Y.; Wu, B.; Sun, Z. Protein engineering: from directed evolution to computational design. Chin. J. Biotechnol. 2019, 35, 1843−1856.

(6) Huang, P. S.; Boyken, S. E.; Baker, D. The coming of age of de novo protein design. Nature 2016, 537 (7620), 320−327.

(7) Lovelock, S. L.; Crawshaw, R.; Basler, S.; Levy, C.; Baker, D.; Hilvert, D.; Green, A. P. The road to fully programmable protein catalysis. Nature 2022, 606 (7912), 49−58.

(8) Mazurenko, S.; Prokop, Z.; Damborsky, J. Machine learning in enzyme engineering. ACS Catal. 2020, 10 (2), 1210−1223.

(9) Jumper, J.; Evans, R.; Pritzel, A.; Green, T.; Figurnov, M.; Ronneberger, O.; Tunyasuvunakool, K.; Bates, R.; Zídek, A.; Potapenko, A.; et al. Highly accurate protein structure prediction with AlphaFold. Nature 2021, 596 (7873), 583−589.

(10) Baek, M. Efficient and accurate prediction of protein structures and interactions using RoseTTAFold. Acta Crystallogr. A 2022, 78, A235.

(11) Xie, M. J.; Du, J. X.; Jia, M. H.; Nie, X. Y.; Zhang, X. L.; Hu, Y.; Nian, B. B. Computer-aided techniques in the engineering of enzyme binding pockets: new perspectives and frontiers. J. Agric. Food Chem. 2025, 73 (33), 20600−20615.

(12) Cui, X. C.; Zheng, Y.; Liu, Y.; Yuchi, Z.; Yuan, Y. J. AI-driven de novo enzyme design: Strategies, applications, and future prospects. Biotechnol. Adv. 2025, 82, 108603.

(13) Watson, J. L.; Juergens, D.; Bennett, N. R.; Trippe, B. L.; Yim, J.; Eisenach, H. E.; Ahern, W.; Borst, A. J.; Ragotte, R. J.; Milles, L. F.; et al. De novo design of protein structure and function with RFdiffusion. Nature 2023, 620 (7976), 1089−1100.

(14) Dauparas, J.; Anishchenko, I.; Bennett, N.; Bai, H.; Ragotte, R. J.; Milles, L. F.; Wicky, B. I. M.; Courbet, A.; de Haas, R. J.; Bethel, N.; et al. Robust deep learning-based protein sequence design using ProteinMPNN. Science 2022, 378 (6615), 49−55.

(15) Khan, M. F. Enhancing stability of enzymes for industrial applications: molecular insights and emerging approaches. World J. Microbiol. Biotechnol. 2025, 41 (10), 362.

(16) Khan, M. F.; Murphy, C. D. Fluorotelomer alcohols are efficiently biotransformed by Cunninghamella elegans. Environ. Sci. Pollut. Res. 2023, 30 (9), 23613−23623.

(17) Yuan, L.; Shafaei, S.; Zhao, H. M. Enzyme property prediction using artificial intelligence. Curr. Opin. Chem. Eng. 2026, 51, 101208.

(18) Ge, F. Y.; Chen, G.; Qian, M. J.; Xu, C.; Liu, J.; Cao, J. Q.; Li, X. C.; Hu, D.; Xu, Y. S.; Xin, Y.; et al. Artificial intelligence aided lipase production and engineering for enzymatic performance improvement. J. Agric. Food Chem. 2023, 71 (41), 14911−14930.

(19) Johnson, S. R.; Fu, X. Z.; Viknander, S.; Goldin, C.; Monaco, S.; Zelezniak, A.; Yang, K. K. Computational scoring and experimental evaluation of enzymes generated by neural networks. Nat. Biotechnol. 2025, 43 (3), 396−405.

(20) Thomson, T.; Li, G.; Strilchuk, A.; Cui, H. T.; Wang, B.; Li, B. W. Harnessing artificial intelligence to advance CRISPR-based genome editing technologies. Nat. Rev. Genet. 2026, 27 (3), 212−230.

(21) Yang, J. Y.; Anishchenko, I.; Park, H.; Peng, Z. L.; Ovchinnikov, S.; Baker, D. Improved protein structure prediction using predicted interresidue orientations. Proc. Natl. Acad. Sci. U.S.A. 2020, 117 (3), 1496−1503.

(22) Zhang, X. Y.; Zheng, Y.; Chen, Y.; Zhang, J.; Huang, Y. W.; Zhang, W. Y. Using AlphaFold2 to explore the functions of fungal unspecific peroxygenases. Mol. Catal. 2025, 573, 114850.

(23) Homma, F.; Huang, J.; van der Hoorn, R. A. L. AlphaFold-Multimer predicts cross-kingdom interactions at the plant-pathogen interface. Nat. Commun. 2023, 14 (1), 6040.

(24) Heckmann, D.; Lloyd, C. J.; Mih, N.; Ha, Y. C.; Zielinski, D. C.; Haiman, Z. B.; Desouki, A. A.; Lercher, M. J.; Palsson, B. O. Machine learning applied to enzyme turnover numbers reveals protein structural correlates and improves metabolic models. Nat. Commun. 2018, 9 (1), 5252.

(25) Li, F. R.; Yuan, L.; Lu, H. Z.; Li, G.; Chen, Y.; Engqvist, M. K. M.; Kerkhoven, E. J.; Nielsen, J. Deep learning-based kcat prediction enables improved enzyme-constrained model reconstruction. Nat. Catal. 2022, 5 (8), 662−672.

(26) Yu, H.; Deng, H. X.; He, J. H.; Keasling, J. D.; Luo, X. Z. UniKP: a unified framework for the prediction of enzyme kinetic parameters. Nat. Commun. 2023, 14 (1), 8211.

(27) Wang, S. W.; Xie, J.; Pei, J. F.; Lai, L. H. CavityPlus 2022 Update: An integrated platform for comprehensive protein cavity detection and property analyses with user-friendly tools and cavity databases. J. Mol. Biol. 2023, 435 (14), 168141.

(28) Lv, N.; Cao, Z. X. Subpocket-based analysis approach for the protein pocket dynamics. J. Chem. Theory Comput. 2024, 20 (11), 4909−4920.

(29) Gazizov, A.; Lian, A.; Goverde, C.; Ovchinnikov, S.; Polizzi, N. AF2BIND: Predicting ligand-binding sites using the pair representation of AlphaFold2. bioRxiv 2023.

(30) Abdin, O.; Nim, S.; Wen, H.; Kim, P. M. PepNN: a deep attention model for the identification of peptide binding sites. Commun. Biol. 2022, 5 (1), 503.

(31) Yang, L.; Pu, Z. J.; Wu, J. P.; Liu, X. F.; Wang, Z.; Yu, H. R.; Wang, L. W.; Meng, Y.; Xu, G.; Yang, L. R.; et al. Regulating the N-oxidation selectivity of P450BM3 monooxygenases for N-heterocycles through computer-assisted structure-guided design. Nat. Commun. 2025, 16 (1), 6494.

(32) Cui, H. Y.; Su, Y. F.; Dean, T. J.; Yu, T. H.; Zhang, Z. Y.; Peng, J.; Shukla, D.; Zhao, H. M. Enzyme specificity prediction using cross-attention graph neural networks. Nature 2025, 647 (8090), 639.

(33) Yu, T. H.; Cui, H. Y.; Li, J. C.; Luo, Y. A.; Jiang, G. D.; Zhao, H. M. Enzyme function prediction using contrastive learning. Science 2023, 379 (6639), 1358−1363.

(34) Merino, G. A.; Saidi, R.; Milone, D. H.; Stegmayer, G.; Martin, M. J. Hierarchical deep learning for predicting GO annotations by integrating protein knowledge. Bioinformatics 2022, 38 (19), 4488− 4496.

(35) Yang, M.; Fehl, C.; Lees, K. V.; Lim, E. K.; Offen, W. A.; Davies, G. J.; Bowles, D. J.; Davidson, M. G.; Roberts, S. J.; Davis, B. G. Functional and informatics analysis enables glycosyltransferase activity prediction. Nat. Chem. Biol. 2018, 14 (12), 1109.

(36) Zheng, N.; Cai, Y. C.; Zhang, Z. H.; Zhou, H. M.; Deng, Y.; Du, S.; Tu, M.; Fang, W.; Xia, X. L. Tailoring industrial enzymes for thermostability and activity evolution by the machine learning-based iCASE strategy. Nat. Commun. 2025, 16 (1), 604.

(37) Chakravorty, D.; Khan, M. F.; Patra, S. Thermostability of Proteins Revisited Through Machine Learning Methodologies From Nucleotide Sequence to Structure. Curr. Biotechnol. 2017, 6, 39−49.

(38) Khan, M. F.; Khan, M. T. AI-Driven Enzyme Engineering: Emerging Models and Next-Generation Biotechnological Applications. Molecules 2026, 31 (1), 45.

(39) Zhang, X. J.; Li, X. Y.; Gu, W.; Wang, C. L.; Zhou, T. S.; Liu, Z. Q.; Zheng, Y. G. Stability and Activity Collaborative Improvement of Carbonyl Reductase Based on the Modification Strategy for Transition Zone of the Flexible and Rigid Regions: An Application for Vibegron Chiral Intermediate Synthesis in High Efficiency. J. Agric. Food Chem. 2025, 73 (29), 18353−18365.

(40) Cai, H. X.; Zhang, H. M.; Zhao, D. C.; Wu, J. X.; Wang, L. FP-GNN: a versatile deep learning architecture for enhanced molecular property prediction. Briefings Bioinf. 2022, 23 (6), bbac408.

<!-- page 15 | read_via: text-layer -->

(41) Bepler, T.; Berger, B. Learning the protein language: Evolution, structure, and function. Cell Syst. 2021, 12 (6), 654−669.

(42) Gao, C. Y.; Yang, G. Y.; Ding, X. W.; Xu, J. H.; Cheng, X. L.; Zheng, G. W.; Chen, Q. Engineering of halide methyltransferase BxHMT through dynamic cross-correlation network analysis. Angew. Chem., Int. Ed. 2024, 63 (25), No. e202401235.

(43) Li, Y. Y.; Li, C.; Huang, H.; Rao, S. Q.; Zhang, Q.; Zhou, J. W.; Li, J. H.; Du, G. C.; Liu, S. Significantly enhanced thermostability of aspergillus niger xylanaseby modifying its highly flexible regions. J. Agric. Food Chem. 2022, 70 (15), 4620−4630.

(44) Wu, Q. H.; Zhang, C. N.; Dong, W. Q.; Lu, H. Y.; Yang, Y.; Li, W. W.; Xu, Y. Q.; Li, X. T. Simultaneously enhanced thermostability and catalytic activity of xylanase from Streptomyces rameus L2001 by rigidifying flexible regions in loop regions of the n-terminus. J. Agric. Food Chem. 2023, 71 (34), 12785−12796.

(45) Luo, J.; Song, C. S.; Cui, W. J.; Han, L. C.; Zhou, Z. M. Counteraction of stability-activity trade-off of nattokinase through flexible region shifting. Food Chem. 2023, 423, 136241.

(46) Khan, M. F. Recent advances in microbial enzyme applications for sustainable textile processing and waste management. Science 2025, 7 (2), 46.

(47) Zhao, Y.; Chen, K.; Yang, H. X.; Wang, Y. T.; Liao, X. J. Semirational design based on consensus sequences to balance the enzyme activity-stability trade-off. J. Agric. Food Chem. 2024, 72 (12), 6454−6462.

(48) Wang, L. Y.; Tang, H.; Zhao, J. Q.; Wang, M. N.; Xue, Y. P.; Zheng, Y. G. Correlation analysis of key residue sites between computational-aided design thermostability d-amino acid oxidase and ancestral enzymes. J. Agric. Food Chem. 2023, 71 (50), 20177−20186.

(49) Sumida, K. H.; Núñez-Franco, R.; Kalvet, I.; Pellock, S. J.; Wicky, B. I. M.; Milles, L. F.; Dauparas, J.; Wang, J.; Kipnis, Y.; Jameson, N.; et al. Improving protein expression, stability, and function with ProteinMPNN. J. Am. Chem. Soc. 2024, 146 (3), 2054− 2061.

(50) Wang, J.; Lisanza, S.; Juergens, D.; Tischer, D.; Watson, J. L.; Castro, K. M.; Ragotte, R.; Saragovi, A.; Milles, L. F.; Baek, M.; et al. Scaffolding protein functional sites using deep learning. Science 2022, 377 (6604), 387−394.

(51) Yeh, A. H. W.; Norn, C.; Kipnis, Y.; Tischer, D.; Pellock, S. J.; Evans, D.; Ma, P.; Lee, G. R.; Zhang, J. Z.; Anishchenko, I.; et al. De novo design of luciferases using deep learning. Nature 2023, 614 (7949), 774−780.

(52) Repecka, D.; Jauniskis, V.; Karpus, L.; Rembeza, E.; Rokaitis, I.; Zrimec, J.; Poviloniene, S.; Laurynenas, A.; Viknander, S.; Abuajwa, W.; et al. Expanding functional protein sequence spaces using generative adversarial networks. Nat. Mach. Intell. 2021, 3 (4), 324− 333.

(53) Lauko, A.; Pellock, S. J.; Sumida, K. H.; Anishchenko, I.; Juergens, D.; Ahern, W.; Jeung, J. H.; Shida, A. F.; Hunt, A.; Kalvet, I.; et al. Computational design of serine hydrolases. Science 2025, 388 (6744), No. eadu2454.

(54) Jiang, K.; Yan, Z.; Matteo Di Bernardo, R. S. Rapid in silico directed evolution by a protein language model with EVOLVEpro. Science 2025, 387 (6732), No. eadr6006.

(55) Hu, R. E.; Yu, C. H.; Ng, I. S. GRACE: Generative redesign in artificial computational enzymology. ACS Synth. Biol. 2024, 13 (12), 4154−4164.

(56) Li, Z. D.; Qiao, G.; Wang, X. H.; Wang, M.; Cheng, J. Y.; Hu, G. P.; Li, X. M.; Wu, J.; Liu, J.; Gao, C.; et al. De novo designed protein guiding targeted protein degradation. Nat. Commun. 2025, 16 (1), 6598.

(57) Liao, L. T.; Han, L. C.; Sun, Y. F.; Du, X. X.; Wu, Y. L.; Luo, J. Y.; Li, J. H.; Du, G. C.; Zhang, G. Q. Engineering β-galactosidase with enhanced catalytic and transglycosylation activity for gos production. J. Agric. Food Chem. 2026, 74 (1), 1203−1212.

(58) Huang, A.; Song, X. H.; Song, L. L.; Pan, S. S.; Tian, J. X.; Wang, P. F.; Ju, S. Y.; Wang, Y. J. Reshaping the substrate-binding pocket of ene-reductase for enhanced and inverted stereoselectivity: A concise access to the stereocomplementary chiral GABA derivatives. ACS Catal. 2025, 15 (3), 1961−1972.

(59) Norton-Baker, B.; Komp, E.; Gado, J. E.; Denton, M. C. R.; Mathews, I. I.; Murphy, N. P.; Erickson, E.; Storment, O. O.; Sarangi, R.; Gauthier, N. P.; et al. Machine learning-guided identification of PET hydrolases from natural diversity. ACS Catal. 2025, 15 (18), 16070−16083.

(60) Cao, J. R.; Fan, F. F.; Lyu, C.; Hu, S.; Zhao, W. R.; Mei, J. Q.; Qiu, S.; Mei, L. H.; Huang, J. Pocket modification of co-amine transaminase AtATA for overcoming the trade-off between activity and stability toward 1-acetonaphthone. Engineering 2023, 30, 203− 214.

(61) Zheng, N.; Long, M. F.; Zhang, Z. H.; Zan, Q. J.; Osire, T.; Zhou, H. M.; Xia, X. L. Protein-glutaminase engineering based on isothermal compressibility perturbation for enhanced modification of soy protein isolate. J. Agric. Food Chem. 2022, 70, 13969−13978.

(62) Bian, S. Q.; Wang, Z. K.; Gong, J. S.; Su, C.; Li, H.; Xu, Z. H.; Shi, J. S. Enhancing the substrate specificity of nitrilase toward aliphatic nitriles based on substrate channel design. ACS Sustainable Chem. Eng. 2025, 13 (14), 5332−5344.

(63) Yi, X. M.; Yu, H. R.; Yu, H. W.; Ye, L. D. Enhancing activity and stability of transaminase through integrated machine learning, rational design, and directed evolution approaches. ACS Catal. 2025, 15 (16), 14150−14160.

(64) Wei, M. J.; Gao, X.; Zhang, W.; Li, C.; Lu, F. P.; Guan, L. J.; Liu, W. D.; Wang, J. W.; Wang, F. H.; Qin, H. M. Enhanced thermostability of an L-rhamnose isomerase for D-allose synthesis by computation-based rational redesign of flexible regions. J. Agric. Food Chem. 2023, 71 (42), 15713−15722.

(65) Li, Z. Y.; Chen, Y.; Chen, X. H.; Guo, Z. J.; Guan, G. Q.; Feng, Y.; Chen, H. Y. Modification and applications of glucose oxidase: optimization strategies and high-throughput screening technologies. World J. Microbiol. Biotechnol. 2025, 41 (7), 266.

(66) Khan, M. F.; Kundu, D.; Hazra, C.; Patra, S. A strategic approach of enzyme engineering by attribute ranking and enzyme immobilization on zinc oxide nanoparticles to attain thermostability in mesophilic lipase for detergent formulation. Int. J. Biol. Macromol. 2019, 136, 66−82.

(67) Hayes, T.; Rao, R.; Akin, H.; Sofroniew, N. J.; Oktay, D.; Lin, Z. M.; Verkuil, R.; Tran, V. Q.; Deaton, J.; Wiggert, M.; et al. Simulating 500 million years of evolution with a language model. Science 2025, 387 (6736), 850−858.

(68) Nguyen, E.; Poli, M.; Durrant, M. G.; Kang, B.; Katrekar, D.; Li, D. B.; Bartie, L. J.; Thomas, A. W.; King, S. H.; Brixi, G.; et al. Sequence modeling and design from molecular to genome scale with Evo. Science 2024, 386 (6723), No. eado9336.

(69) Liu, Y. F.; Wang, S.; Dong, J. X.; Chen, L. H.; Wang, X. Y.; Wang, L.; Li, F. D.; Wang, C. C.; Zhang, J. H.; Wang, Y. Z.; et al. De novo protein design with a denoising diffusion network independent of pretrained structure prediction models. Nat. Methods 2024, 21 (11), 2107−2116.

(70) Luo, Y. N.; Jiang, G. D.; Yu, T. H.; Liu, Y.; Vo, L.; Ding, H. T.; Su, Y. F.; Qian, W. W.; Zhao, H. M.; Peng, J. ECNet is an evolutionary context-integrated deep learning framework for protein engineering. Nat. Commun. 2021, 12 (1), 5743.

(71) Lutz, I. D.; Wang, S. Z.; Norn, C.; Courbet, A.; Borst, A. J.; Zhao, Y. T.; Dosey, A.; Cao, L. X.; Xu, J. W.; Leaf, E. M.; et al. Top-down design of protein architectures with reinforcement learning. Science 2023, 380 (6642), 266−273.

(72) Yang, J.; Li, F. Z.; Arnold, F. H. Opportunities and challenges for machine learning-assisted enzyme engineering. ACS Cent. Sci. 2024, 10 (2), 226−241.

(73) Chen, B.; Khan, M. T.; George, G.; Sellathurai, M.; Ding, Y.; Mota, J. F. C.; Lee, J. COMET co-optimization of a cnn model using efficient-hardware OBC techniques. arXiv 2025, arXiv:2510.03516.

(74) Khan, M. T.; Yantir, H. E.; Salama, K. N.; Eltawil, A. M. Architectural trade-off analysis for accelerating LSTM network using radix-r OBC scheme. IEEE Trans. Circuits Syst. I Regul. Pap. 2023, 70 (1), 266−279.

<!-- page 16 | read_via: text-layer -->

(75) Yalamarthy, K. P.; Dhall, S.; Khan, M. T.; Shaik, R. A. Low-complexity distributed-arithmetic-based pipelined architecture for an LSTM network. IEEE Trans. Very Large Scale Integr. Syst. 2020, 28 (2), 329−338.

(76) Alhartomi, M. A.; Khan, M. T.; Alzahrani, S.; Alzahmi, A.; Shaik, R. A.; Hazarika, J.; Alsulami, R.; Alotaibi, A.; Al-Harthi, M. Low-area and low-power VLSI architectures for long short-term memory networks. IEEE J. Emerg. Sel. Topics Circuits Syst. 2023, 13 (4), 1000−1014.

(77) Khan, M. T.; Alhartomi, M. A. Digit-serial da-based fixed-point RNNs: A unified approach for enhancing architectural efficiency. IEEE Transact. Neural Networks Learn. Syst. 2025, 36 (5), 8240− 8254.

(78) Anishchenko, I.; Pellock, S. J.; Chidyausiku, T. M.; Ramelot, T. A.; Ovchinnikov, S.; Hao, J.; Bafna, K.; Norn, C.; Kang, A.; Bera, A. K.; et al. De novo protein design by deep network hallucination. Nature 2021, 600 (7889), 547−552.
