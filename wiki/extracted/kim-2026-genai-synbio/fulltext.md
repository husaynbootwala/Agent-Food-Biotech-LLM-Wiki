<!-- Lossless extraction of raw/"GenAI for synbio.pdf" (source slug: kim-2026-genai-synbio).

Base method: PyMuPDF 1.28.2 text layer, blocks placed in two-column reading order; Docling 2.140.0
used as a word-level cross-check only (it drops the three em dashes and inserts image placeholders,
so it is not the base). Removed: the running heads ("ll", "Perspective"), the journal/page footer
line on every page and the page-1 copyright line. Nothing else was dropped.

Paragraphs broken by a column or page break are joined so that no word stays split; where the join
crosses a page, the point of the break is marked inline with a page comment, so a locator for any
sentence is still exact. Line-break hyphens before a lowercase letter were closed up; the 18 cases
before an uppercase letter were each inspected (see audit.md).

Superscript reference-call numbers are kept exactly where the text layer places them, as spaced
digits after the word they follow (e.g. "living systems. 1 Early milestones"), because they are
content; no attempt was made to re-raise them.

This article contains no tables and no display equations. -->

<!-- page 1 | read_via: text-layer -->

*Article type as printed:* Perspective

# Generative AI for synthetic biology: Designing biological parts, circuits, and genomes

Nayoung Kim, 1,2,3,5 Giuliano De Carluccio, 1,2,5 Kehan Zhang, 1,2,3,5 and James J. Collins 1,2,3,4, * 1 Wyss Institute for Biologically Inspired Engineering, Harvard University, Boston, MA 02215, USA 2 Institute for Medical Engineering and Science, Massachusetts Institute of Technology, Cambridge, MA 02139, USA 3 Broad Institute of MIT and Harvard, Cambridge, MA 02139, USA 4 Department of Biological Engineering, Massachusetts Institute of Technology, Cambridge, MA 02139, USA 5 These authors contributed equally *Correspondence: jimjc@mit.edu https://doi.org/10.1016/j.cels.2026.101533

## SUMMARY

Synthetic biology aims to achieve predictable, programmable control over living systems by designing and engineering biological components and functions. Over the past 25 years, the field has advanced from foundational molecular tools to increasingly complex systems-level architectures. A new inflection point has emerged with the integration of generative artificial intelligence (AI), catalyzing a fundamental shift in how biological design is conceived and executed. Generative AI now enables the data-driven creation of novel designs with predictable functionality and context-aware precision. Here, we examine the convergence of synthetic biology and generative AI, highlighting key innovations at this emerging frontier of deep generative design across biological parts and systems. We discuss how design frameworks have evolved and outline the opportunities and challenges that lie ahead, spanning biomolecular elements, genetic circuits, and genomes. Finally, we propose a roadmap for how generative AI can unlock a new era of predictable, programmable synthetic biological systems.


## INTRODUCTION

Synthetic biology was founded on the bold proposition that biological systems could be deciphered, reprogrammed, and designed using mathematical and engineering principles, fundamentally transforming our understanding and control of living systems. 1 Early milestones in the field were marked by the creation of synthetic gene circuits composed of modular biological parts that performed programmable operations, analogous to electrical circuits. Two seminal circuits, the genetic toggle switch 2 and the repressilator, 3 defined this foundational phase and demonstrated the feasibility of engineering cellular behavior with controllable genetic components. As synthetic biology enters its second quarter-century as a formalized discipline, it has advanced markedly in its capacity to precisely control and design biological functions within living systems.

The evolution of synthetic biology has been propelled by cross-disciplinary innovations, among which the integration of artificial intelligence (AI), particularly deep learning (DL), stands out as especially transformative. Early applications of AI in synthetic biology focused on supervised predictive modeling to uncover regulatory logic from large-scale biological datasets. More recently, AI has shifted from inference toward creation through the emergence of generative AI (Figure 1). Advances in deep generative models now enable AI to learn latent biological design principles from high-dimensional data and to generate novel designs guided by these principles (Figure 2). 4–6,11–15 Inspired by large language models (LLMs) in natural-language processing, biological foundational models have further accelerated this transition. 16–19 Pre-trained on extensive corpora of biological sequences and structures through self-supervised learning without labels, these models capture the generalizable regulatory, biophysical, chemical, and evolutionary ‘‘grammar’’ underlying the biological language of living systems, providing increasingly powerful priors for generative AI.

Despite the relatively short time since generative AI was first integrated into synthetic biology, progress has been striking. This convergence is now reshaping the synthetic biology design framework from the traditional design-build-test-learn (DBTL) cycle 20 toward a learn-design-build-test (LDBT) paradigm, 21,22 transforming the process from rule-based to data-driven design. In this perspective, we focus on this emerging frontier: the use of AI not merely to analyze or predict but to forward-engineer and create de novo biological parts and systems. We refer readers to several comprehensive reviews covering AI model architectures, 4–10 protein design frameworks, 23–28 predictive modeling, 29–33 and broader AI applications across biological domains. 16,21,34–41 While metabolic engineering, pathway design, and retrobiosynthesis remain critical areas of synthetic biology, they are not the focus of this perspective. Readers seeking deeper coverage of these topics are directed to recent reviews. 42–48

Advances at the interface of generative AI and synthetic biology are rapidly expanding the accessible design space and accelerating its exploration beyond the limits of rule-based design approaches. Here, we examine generative AI-driven design frameworks for the de novo creation of synthetic biological parts and systems, guided by sequence-structure-composition-function <!-- page 2 continues this paragraph | read_via: text-layer --> principles, with an emphasis on those leveraging deep generative models. We focus on programmability with contextual precision across this framework, encompassing the synthetic biological contexts that define user-specified design objectives such as element type, regulatory function, and sequence, structural, or compositional constraints, as well as the biological contexts in which engineered sequences operate, including cell type, cell state, species, developmental stages, and relevant environmental conditions. We begin with key advances in de novo protein design, followed by functional RNA and DNA regulatory elements. We then explore efforts to construct higher-order assemblies, such as synthetic biological modules and circuits, and conclude with a forward-looking discussion on genome-scale designs. Finally, we outline emerging frontiers for realizing the full potential of generative AI-enabled synthetic biology.


<!-- page 2 | read_via: text-layer -->

> **Fig. 1.** Conceptual overview of the convergence of generative AI and synthetic biology driving deep generative design Generative AI-integrated design frameworks enable data-driven creation of synthetic biological parts and systems, spanning proteins, RNA and DNA elements, programmable modules, circuits, and genomes. Public and user-curated datasets form the foundation for training generative models. Deep generative models learn latent biological design principles from high-dimensional data, producing de novo sequences, structures, and higher-order assemblies. Biological foundation models, pre-trained on large-scale biological corpora, encode regulatory, biophysical, chemical, and evolutionary patterns that approximate the biological ‘‘grammar’’ of living systems. Generative biological foundation models leverage these learned representations to provide strong priors for generative design tasks. These generative AI-synthetic biology integrated frameworks produce designs guided by sequence-structure-composition-function principles, enabling predictable functionality and context-aware precision.


(extracted file: `figures/fig-1.md`, image `figures/fig-1.png`)

## AI-GUIDED DESIGN OF DE NOVO PROTEINS

Proteins are versatile molecular agents that govern a wide spectrum of cellular processes. They function as sensors, regulators, and effectors within synthetic biological circuits, interfacing with nucleic acids, small molecules, and other proteins to execute programmable functions. Among synthetic biological elements, proteins have seen some of the earliest and most transformative advances in AI integration, driven by large-scale repositories such as UniProt and the Protein Data Bank (PDB). 49,50 Landmark developments in structure prediction algorithms, such as AlphaFold, 51–53 trRosetta, 54 and RoseTTAFold, 55 now enable reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions, catalyzing rapid progress in the field.

Generative AI has introduced a conceptual shift in protein design, reshaping conventional frameworks that relied on rational design and iterative optimization guided by biophysical and biochemical expertise. 24,28 Beyond knowledge-based modeling grounded in explicit rules, generative AI models extract design principles from large-scale datasets, capturing implicit constraints that govern protein foldability and function. 26,27

These advances are redefining protein design, though their integration into synthetic biological systems remains in its early stages. Current efforts primarily focus on structurally well-characterized proteins, such as enzymes and antibodies, but expanding capabilities are enabling the de novo creation of functional protein binders and DNA-binding proteins with regulatory potential. Progress along this trajectory is establishing a foundation for programmable protein modules capable of operating predictably within synthetic biological circuits (Figure 3A).

Early structure-centric protein design frameworks laid the foundation for de novo generation of structurally complex and functionally robust proteins, with growing promise for synthetic biology applications. 56–60 These advances were supported by DL-based sequence-to-structure prediction models 51–55 and structure-to-sequence inverse folding frameworks such as ProteinMPNN 61 and LigandMPNN. 62 Key developments include the generation of new protein backbones from minimal functional or geometric constraints (hallucination) 56 and reconstruction of masked backbone regions around predefined motifs to create functional scaffolds (inpainting). 57 Protein surface fingerprint-based frameworks complement backbone-centered strategies by leveraging geometric and chemical features of molecular surfaces to capture recognition interfaces. 58–60 These approaches have enabled the design of protein binders targeting <!-- page 3 continues this paragraph | read_via: text-layer --> complex molecules such as immune checkpoint receptors, with validated binding demonstrated in human cells. 60


<!-- page 3 | read_via: text-layer -->

> **Fig. 2.** Overview of deep generative models for generative biology Deep generative models encompass variational autoencoders (VAEs), generative adversarial networks (GANs), autoregressive models such as sequence-to-sequence (seq2seq) encoder-decoder transformers, and diffusion models. When scaled through large-scale pretraining, these frameworks give rise to generative foundation models, including autoregressive language models such as generative pre-trained transformers (GPTs). These models learn latent representations from training data and generate de novo synthetic biological sequences, structures, and compositions within higher-order systems designed for context-specific functionality and modularity. For in-depth discussion of these architectures and their strengths and limitations, we direct readers to several comprehensive reviews. 4–10


(extracted file: `figures/fig-2.md`, image `figures/fig-2.png`)

Achieving de novo protein design with higher degrees of controllability and programmability represents a critical next step for broader synthetic biological systems. A major technical leap has emerged with generative diffusion 63–75 and flow matching 76–78 frameworks such as RFdiffusion, 65 ProteinSGM, 66 and Chroma. 67 RFdiffusion fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from randomized residue frames, either unconditionally or steered toward desired symmetries, binding sites, or functional motifs. 65

This enables the design of higher-order architectures with diverse symmetries, including small-molecule-binding proteins and protein binders with in vitro validated folding and binding. The modular generative framework Chroma 67 allows precise user-defined control over designs through constraints such as structural features, semantic context, and natural-language prompts. Continued fine-tuning has extended the applicability of these frameworks to structurally and functionally complex proteins, including antibodies. 74,75

Recent developments at the interface of synthetic biology and generative AI-based protein design are enabling de novo proteins to interact with endogenous proteins and genes, gene-editing modules, and therapeutic targets, thereby regulating and intervening in biological processes. Multi-step design workflows that integrate multiple DL-based and biophysics-informed models generate proteins that are context-aware across sequence, structural, and functional levels. 79–81 For example, Glasscock et al. combined physics-based Rosetta modeling with diverse DL design modules to create transcriptional repressors and activators, experimentally validated in Escherichia coli (E. coli). 80 Similarly, orthogonal minibinders such as EndoTags were engineered to engage endogenous receptors and modulate cellular trafficking and synthetic signaling circuits. 81 By leveraging endocytic activity, EndoTags were genetically fused with soluble protein binders for targeted clearance or with transmembrane proteins to induce receptor degradation with tissue specificity in vivo.

An automated one-shot protein binder design framework further illustrates this convergence, integrating two DL-based frameworks for hallucination-based backbone generation and optimization for enhanced stability and solubility. 82 This yielded protein binders that modulate biological processes relevant to synthetic biology, validated in vitro and in vivo. Examples include binders targeting immune checkpoint and surface receptors on immune cells, a CRISPR-Cas9 binder that modulates gene-editing efficiency, and engineered adeno-associated viruses (AAVs) incorporating cell-type-specific miniprotein binders against HER2 and PD-L1. These advances signal a shift from structural protein generation toward functionally context-aware, system-integrated de novo protein design, highlighting emerging capacity for programmable control in synthetic biological systems.

In parallel with structure-guided advances, sequence-based de novo protein design has been transformed by protein language models (PLMs). 18,83 Through pretraining on massive unlabeled datasets, PLMs capture physicochemical, structural, functional, and evolutionary information encoded in amino acid sequences. 19,84,85 Common pretraining strategies include bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives that learn to recover masked amino acids. 86–91 Representative examples include Meta’s Evolutionary Scale Modeling (ESM) series, 89–91 with ESM-3 supporting generative modeling through integrated sequence, structure, and function representations. 91 Autoregressive PLMs, such as those based on generative pre-trained transformer (GPT) architectures, <!-- page 4 continues this paragraph | read_via: text-layer --> sequentially predict amino acids to produce coherent, functional sequences, 92–99 exemplified by the ProGen family. 92–94 Discrete diffusion-based PLMs such as EvoDiff 100 and DPLM 101 extend generative capabilities beyond autoregressive approaches. 100–102


<!-- page 4 | read_via: text-layer -->

> **Fig. 3.** Examples of AI-designed synthetic biological components (A) Proteins; (B) RNA elements; and (C) DNA elements.


(extracted file: `figures/fig-3.md`, image `figures/fig-3.png`)

Although their application to synthetic biological systems remains limited, PLMs are becoming increasingly important for biologically grounded and functionally integrated protein design. Their utility can be extended through transfer learning approaches that couple PLM-derived embeddings with specialized modules, perturb targeted representations, or fine-tune models for specific biological contexts, including post-translational modifications, 103 fusion oncoproteins, 104 DNA-binding proteins, 105 antimicrobial peptides, 106 and therapeutic peptide binders. 107,108 Integration of PLM-based generative models into in silico directed evolution platforms such as EVOLVEpro 109 is further accelerating context-specific protein engineering through model-guided exploration and iterative optimization. Active learning within this framework identifies experiments expected to yield maximal information gain and enables the generation of highly active mutants with minimal evolutionary cycles. EVOLVEpro demonstrated functional optimization across diverse protein classes, including miniature CRISPR nucleases, antibodies, and RNA polymerases validated in human cells and mice, underscoring the emerging potential of PLM-guided synthetic biology. 109

Sequence-centric and emerging sequence-structure co-design frameworks are rapidly evolving through integration with discrete diffusion 100–102,110–118 and discrete flow matching. 119–121 Notably, zero-shot text-to-protein generation using natural-language prompts without supervised training or class-specific labeled examples has demonstrated early potential. 118

Despite promise, these approaches remain early in development, with limited experimental validation and narrow biological scope. Nonetheless, recent studies demonstrate growing biological relevance, exemplified by antibody designs with enhanced stability and affinity, 114 therapeutic peptides with improved binding and permeability, 115 and transmembrane proteins retaining essential structural domains. 116

AI-guided de novo protein design frameworks are increasingly enabling the generation of realistic, structurally complex, and functionally plausible proteins, while driving broader innovation in biological component design. Yet much work remains focused on model sophistication for a limited set of proteins, with substantial gaps in designing proteins that operate in synthetic biological systems. High-performing de novo designs remain rare, and experimental validation continues to be a bottleneck, often limited to computational or in vitro assessments of protein folding, stability, or binding. Progress will depend on closer coordination with synthetic biology to expand the regulatory and functional scope of de novo protein design. Greater emphasis <!-- page 5 continues this paragraph | read_via: text-layer --> on experimental validation, alongside model development, is essential to bridge computational design and biological realization. Advancing programmable, modular protein designs capable of regulating diverse biological functions will be key to realizing protein modules that operate with precision control in complex synthetic biological systems.


<!-- page 5 | read_via: text-layer -->

## AI-GUIDED DESIGN OF DE NOVO RNA ELEMENTS

RNA molecules perform diverse and essential roles in synthetic biology, encompassing genetic information transfer, gene expression regulation, and biochemical catalysis. RNA regulatory elements constitute a versatile molecular toolkit within synthetic biological networks, spanning small functional elements such as aptamers and ribozymes, core translational enablers including transfer RNA (tRNA), ribosomal RNA (rRNA), and messenger RNA (mRNA), and regulatory control elements such as ribosome-binding sites (RBSs) and untranslated regions (UTRs). Advances in AI for proteins, as discussed above, have built momentum for the growing application of AI frameworks to RNA synthetic biology. Current approaches draw on curated repositories such as RNAcentral and Rfam 122–127 and transcriptome-scale functional datasets derived from high-throughput sequencing. 7,122,128 Despite this progress, most current AI efforts remain focused on structure prediction 129–131 and sequence-function inference, 39,132–138 with relatively limited exploration of generative AI-guided design of de novo functional RNA elements.

Compared with the rapid progress in protein design, generative AI for RNA components remains comparatively underexplored. RNA design is intrinsically constrained by a limited nucleotide alphabet, high sequence degeneracy, substantial structural flexibility, and the diversity and complexity of RNA regulation, which is inherently dynamic, temporal, and strongly dependent on biological context. 129–131 These intrinsic challenges are compounded by practical limitations such as the scarcity of high-quality functional datasets, the limited availability of experimentally resolved structures, and heterogeneous benchmarks for evaluating sequence, structure, and function prediction. Compared with proteins, which benefit from tighter structure-function relationships and extensive structure-annotated datasets that support robust generative design, the RNA design space remains far less comprehensively mapped, making the progression from prediction to de novo generation considerably more difficult. While these intrinsic and practical complexities also challenge supervised predictive modeling, their impact is more pronounced in generative tasks, which require models to generalize beyond well-characterized domains and synthesize realistic, functional designs from limited and often noisy data. Together, these intricacies present both challenges and compelling opportunities for generative AI, motivating efforts toward de novo creation of regulatory RNA elements for programmable control in the context of synthetic biology applications (Figure 3B).

Regulatory RNA elements are often defined by their structural conformations, which determine functional specificity. Structure-driven generative RNA frameworks have advanced by leveraging the structural basis of regulatory function. 139–141

RhoDesign represented a key advance toward tertiary structure-aware RNA design, employing geometric representation learning with transformer architectures trained on large-scale structural datasets 50 and DL 142 -predicted tertiary structures. 140 This approach enabled de novo generation of fluorescent aptamers that maintained fold integrity and ligand responsiveness, with experimental validation confirming activity. Ongoing efforts aim to incorporate richer biophysical and functional context through increasingly sophisticated models, broadening the scope of generative RNA design within synthetic biological systems, although most advances to date remain computational and validated primarily in silico. 143–147 A representative example, RiboDiffusion, applies discrete diffusion with tertiary structure conditioning to generate diverse regulatory RNA classes, including rRNAs, tRNAs, small RNAs, and ribozymes, though validation is currently limited to in silico folding analyses. 144

In parallel, sequence-centric frameworks have leveraged learned representations from large RNA sequence datasets to infer design principles linking sequence to function. 148,149 Early demonstrations include RaptGen, which generated novel aptamers by interpolating across functional sequence space from SELEX (systematic evolution of ligands by eponential enrichment) enriched libraries, retaining high target affinity in vitro. 148 More recently, family-spanning frameworks have captured motif, activity, and phylogenetic relationships across diverse RNA families, 149 enabling the design of regulatory RNAs including rRNAs, tRNAs, and ribozymes, with de novo ribozymes exhibiting experimentally validated catalytic and aminoacylation activity.

Functionally annotated high-throughput datasets have advanced sequence-to-function-guided RNA design, enabling the creation of RNA elements within synthetic biological systems. For example, Riley et al. integrated a convolutional neural network (CNN)-based activity predictor with a generative adversarial network (GAN)-based generator to design bacterial regulatory RNA sequences, including RBSs that achieved targeted experimental outputs. 150 In mammalian systems, Castillo-Hair et al. used massively parallel reporter assay (MPRA) datasets with a CNN-based activity predictor in a GAN-based iterative framework to produce short fragments (25 or 50 nt) within 5′ UTRs that enhanced translation of a gene-editing enzyme in human cells. 151

The emergence of RNA foundation models (RFMs) represents a major advance in RNA synthetic biology. Pre-trained on massive transcriptomic datasets, 122–126 RFMs capture sequence, structural, and evolutionary grammars embedded in large-scale RNA data. BERT-based architectures with MLM objectives have been developed to learn RNA representations, supporting applications primarily in structure and function prediction. 142,152–159 Although not explicitly generative, predictive RFMs have demonstrated design-guiding potential. For instance, UTR-LM, pre-trained on endogenous 5′ UTR datasets and fine-tuned to predict ribosome loading, enabled the identification of functional 5′ UTRs. 156 These sequences were subsequently optimized through iterative model-guided mutagenesis, with experimental validation confirming modulation of protein expression in human cells.

More recently, generative RFMs have progressed toward de novo RNA element design. 160–164 These platforms employ <!-- page 6 continues this paragraph | read_via: text-layer --> transformer and diffusion architectures to model diverse RNA classes of growing relevance to synthetic biology. GPT-style autoregressive frameworks generate RNA sequences token by token, 160–164 enabling the design of functional RNAs such as rRNAs 161 and protein-binding RNAs, 162 with potential applications in engineered RNA-protein interaction modules. Masked discrete diffusion model-based RFMs further enable unconditional and conditional generation of regulatory RNAs, including computationally validated tRNAs. 163


<!-- page 6 | read_via: text-layer -->

Continued progress is expanding the biological scope of RFMs at the interface of generative AI and synthetic biology. GEMORNA introduced a multimodal transformer framework for de novo mRNA design, 164 combining an encoder-decoder model that generates coding sequences (CDSs) from protein inputs with a decoder-only model producing UTRs fine-tuned using experimental metrics of translational efficiency and stability. Experimental validation demonstrated robust antibody responses in mice vaccinated with COVID-19 mRNAs incorporating the designed CDSs, along with cellular validation of full-length and circular mRNAs exhibiting improved durability and protein expression.

Deep generative RNA design is emerging as a promising yet nascent frontier in synthetic biology. Recent advances draw methodological inspiration from protein design, yet are shaped by RNA’s inherent complexity and context-dependent sequence-structure-function relationships. Momentum is building through increasingly sophisticated generative AI and large-scale generative RFMs. Growing interest in RNA therapeutics has accelerated the design space from microbial to mammalian systems and clinical applications. Although high-throughput, functionally annotated datasets have enabled function-guided RNA design, progress remains limited to a few well-characterized contexts, such as bacterial RBSs and human UTRs. Data scarcity remains a central bottleneck but also an opportunity for innovation. Future progress will depend on coordinated efforts to generate and share well-characterized, functionally annotated datasets encompassing underexplored regulatory RNA classes, such as internal ribosome entry sites (IRESs), pre-mRNAs, and long non-coding RNAs. As generative AI matures and broadens the accessible RNA design space, it is poised to enrich the synthetic biology toolkit with programmable RNA regulators that enhance modularity and control within synthetic biological systems.

## AI-GUIDED DESIGN OF DE NOVO DNA ELEMENTS

DNA encodes the genetic blueprint for biological function and serves as a central component of synthetic biological systems. The regulatory roles of DNA elements in synthetic biology are exemplified by cis-regulatory elements (CREs), including promoters, enhancers, silencers, and insulators. 165 These elements govern spatiotemporal gene expression and form the foundation of synthetic gene circuit design. Integration of AI into this design space has been enabled by extensive foundational resources, including large-scale sequence repositories, such as GenBank, RefSeq, and the Sequence Read Archive (SRA), 127,166,167 together with genomics and epigenomics consortia, such as the Encyclopedia of DNA Elements (ENCODE) project and Roadmap Epigenomics, 168–170 now consolidated in publicly accessible databases. These developments, combined with advances in genome, epigenome, and regulome profiling, 171–174 high-throughput functional assays, 175–177 and DL-driven inference of regulatory grammar, 31–33,178–186 have generated detailed maps of regulatory landscapes across diverse biological contexts, establishing the foundation for emerging generative AI frameworks at the DNA level.

Generative AI is redefining DNA regulatory design toward data-driven, de novo creation of regulatory elements with novel gene control functions, aligning with synthetic biology’s central aim of biological reprogramming. Unlike protein and RNA design, which often emphasize structural objectives, DNA element design operates primarily within a sequence-defined landscape. Despite the abundance of resources and the relative simplicity of DNA sequence-function principles, current generative AI frameworks remain limited in scope, leaving much of the vast regulatory landscapes, spanning a million annotated elements across human and mouse genomes, 168–170 largely unexplored. Challenges arise from the intrinsic complexity of cis-regulatory logic, governed by chromatin state, transcription factor binding, epigenetic landscapes, and higher-order architectural features that vary across biological contexts. 187

Emerging generative AI frameworks are increasingly capable of incorporating these dependencies into design objectives. Their growing sophistication is advancing beyond sequence plausibility toward the rational, programmable design of DNA regulatory elements with predictable function, positioning them as powerful tools for synthetic biology (Figure 3C).

Early applications of generative AI for de novo DNA element design largely concentrated on constructing functionally plausible synthetic CRE variants in bacterial and yeast systems. 188,189 A pioneering study employed a Wasserstein GAN (WGAN) trained on native E. coli promoters to generate synthetic variants with tunable expression strengths, which were validated in E. coli. 188 Enhancer design was similarly explored through a GAN-based activation-maximizing framework that coupled a fitness predictor and a similarity comparator to jointly optimize regulatory activity and sequence diversity. 189 These studies established the feasibility of generative AI-guided synthetic CRE variant designs but remained confined to functional plausibility within isolated elements without capturing long-range or combinatorial dependencies. Progress toward coordinated multi-element design was achieved through models trained on native yeast genomic sequences and fine-tuned across the full transcriptional dynamic range. 190 These frameworks enabled the de novo synthesis of multi-component regulatory architectures comprising promoters, UTRs, and terminators, paving the way for more programmable and reliable gene regulation in synthetic biology.

Subsequent advances have shifted from generating plausible variants to the guided design of functional DNA regulatory elements conditioned on specific objectives in synthetic biology. Conditional GANs represented an early step in this direction. DeepSEED, for example, designs synthetic promoters by optimizing flanking sequences around transcription factor binding sites conditioned on user-defined seed elements. 191 This approach captures promoter regulatory grammar and enables the design of prokaryotic and eukaryotic small-molecule-inducible synthetic promoters, validated in E. coli and human cells.


<!-- page 7 | read_via: text-layer -->

More recent progress has been driven by discrete diffusion and flow-matching models, advancing beyond unconditional generation 192 toward guided, context-aware CRE design conditioned on functional properties. 121,193–200 Although most remain primarily computationally validated, these frameworks represent a significant architectural advance toward programmable DNA regulatory element design. A notable development is a discrete diffusion-based framework that enables guided de novo generation of cell-type-specific DNA regulatory sequences within chromatin-accessible DNase I hypersensitive sites (DHSs). 197

Validated primarily in silico, 185,186 this approach generates sequences encoding cell-type-dependent chromatin accessibility and gene expression levels, demonstrating the capacity to capture chromatin context essential for functional design in synthetic biology.

Despite growing efforts in generative AI to incorporate more sophisticated design objectives, predictive DL-guided optimization remains one of the most widely adopted approaches for context-specific regulatory DNA design in synthetic biology. 201–206 These frameworks iteratively refine sequences toward defined objectives through optimization strategies guided by predictive DL models for selection and improvement. Although not explicitly generative, these methods have proven effective in producing functional CREs within synthetic biological systems. A foundational study by Kotopka and Smolke 201 established sequence-to-expression predictive DL-guided iterative design frameworks for high-activity yeast promoters through screening, in silico evolution, and gradient-based optimization. Related work extended predictive DL-guided in silico evolution of yeast promoters by simulating evolutionary regimes such as random genetic drift, directional adaptation, and stabilizing selection, providing a design framework for promoters with targeted expression levels and evolutionary properties. 202 In mammalian systems, the CODA platform represents a further advance. 206 Building on CNN-based sequence-to-transcriptional efficiency prediction derived from MPRA datasets, CODA implements evolutionary, 207 probabilistic, 208 and gradient-based 209 optimization strategies to engineer cell-type-specific enhancers experimentally validated to drive transgene expression across multiple human cell lines.

Recently, iterative evolutionary frameworks have advanced by coupling generative modeling with optimization strategies, integrating de novo sequence generation and iterative refinement to achieve user-defined design objectives. PromoDGDE exemplifies this approach, combining diffusion-GAN-based generation with reinforcement learning and evolutionary optimization. 210 This framework enabled the design of promoters with targeted expression strengths in E. coli and Saccharomyces cerevisiae, achieving over 60% experimental success.

Progress in generative modeling of DNA is accelerating, expanding the capacity for forward engineering and de novo design of functional, context-aware regulatory DNA elements in synthetic biology. Yet the scope and function of truly de novo regulatory sequences remain constrained by the multilayered complexity of the cis-regulatory code. Ongoing advances in generative AI architectures, together with high-resolution functional genomics assays, are increasingly capable of incorporating sophisticated synthetic biology context into design objectives. An emerging frontier leverages genomic language models trained on large-scale genomic corpora to generate de novo regulatory DNA sequences with defined functional profiles, 211 as discussed further below in the section on AI-guided design of synthetic genomes.

As generative AI continues to reshape our ability to model and design DNA sequences, its future impact will hinge on deep integration with synthetic biology. Such integration will expand the regulatory design space to encompass a broader range of programmable and modular DNA elements, embedding synthetic biology principles that address key challenges in reprogramming regulatory logic and modeling coordinated gene expression. As these frameworks mature, they are poised to drive synthetic biology toward increasingly precise, predictive, and programmable control of gene regulation.

## AI-GUIDED DESIGN OF SYNTHETIC BIOLOGICAL MODULES AND CIRCUITS

Synthetic biology seeks to reengineer biological systems by redefining regulatory modules and reprogramming cellular functions through design principles rooted in computation and control theory. Central to this pursuit is the design and construction of synthetic biological circuits: engineered networks composed of modules such as sensors, processors, and actuators. These networks execute logical, dynamic, and feedback-controlled functions that program cellular behavior in context-specific ways. Progress in biological circuit design has been accelerated by community-driven efforts to curate, characterize, and share well-characterized biological parts and models. Foundational infrastructure, including repositories such as Addgene and associated parameter and model databases, 167,212–215 has enabled interoperable data storage and exchange, forming the basis for modular and reproducible biological circuit engineering.

Building on these resources, the field has advanced toward computational automation through platforms such as GenoCAD, 216 iBioSim, 217,218 Cello, 219 and Cello 2.0. 220 These synthetic biology tools mark a shift from manual assembly to algorithmic, rule-based workflows that translate high-level circuit specifications into optimized genetic constructs. Among them, Cello represents a major advance, repurposing the Verilog hardware description language to automate gene circuit design. 219 The platform computationally converts abstract circuit architectures into linear DNA sequences, mapping logic functions onto transcriptional regulators.

Despite these advances, the integration of AI into this domain remains at an early stage. Deciphering the regulatory grammar of higher-order, multilayered circuit architectures through AI is still nascent. Although current generative AI efforts have enabled the design of engineered modules such as sensors and gene-editing systems, circuit-level design remains largely unexplored. Clear opportunities lie ahead, and growing momentum points toward AI-guided, generative, system-level biological circuit design as a next frontier in synthetic biology (Figure 4A).

To date, AI integration in biological circuit engineering has primarily focused on optimizing synthetic control modules that generate programmable responses. Extending beyond regulatory elements that provide the basis for control, these modules <!-- page 8 continues this paragraph | read_via: text-layer --> have been engineered to perform higher-order functions such as sensing, logic processing, and actuation, thereby implementing defined behaviors within synthetic biological circuits. AI has been applied to elucidate design principles and predict module behavior, enabling the forward engineering and de novo creation of modules with programmable functions. 221 Early advances include RNA-based sensors such as optimized RNA toehold switches, 222,223 which reconfigure their secondary structure upon hybridization with a complementary RNA target, exposing a previously inaccessible RBS in bacterial systems to initiate translation. Two complementary DL frameworks established predictive modeling of toehold switch function from large-scale, experimentally characterized datasets, 222,223 with transfer learning facilitating improved RNA toehold switch performance in cell-free assays. 222 More recently, a WGAN-based generative framework enabled the de novo design of toehold switches that outperformed training-set sequences when tested in E. coli. 150


<!-- page 8 | read_via: text-layer -->

> **Fig. 4.** Examples of AI-designed synthetic biological systems (A) Biological modules and circuits; and (B) synthetic genomes.


(extracted file: `figures/fig-4.md`, image `figures/fig-4.png`)

Parallel progress has emerged in protein-based and gene-editing modules. Protein modules include conformationally responsive pseudocyclic binders 224 and hinge proteins 225 that transition between structural states in response to peptide or small-molecule ligands, with implications for integration in protein logic circuits. Extending the design space toward protein-responsive modules, a diffusion-based framework demonstrated the creation of a protease-activated pore-forming peptide suitable for incorporation into synthetic biological circuits. 113 Gene-editing modules have also advanced, encompassing activity prediction, 226 optimization of guide RNA (gRNA) 227 and CRISPR systems, 109 and, more recently, de novo generation of gRNAs 160 and CRISPR systems. 228 For instance, a diffusion-based RFM enabled the de novo design of structurally constrained single gRNAs with improved performance across CRISPR-Cas9, base editing, and prime editing systems, validated in human cells. 160 Extending this direction, de novo CRISPR system design has been achieved using a PLM. 228 In this approach, the ProGen2 PLM 92 was fine-tuned on a curated dataset of CRISPR operons mined from assembled genomes and metagenomes, generating diverse Cas9-like effector proteins that functioned effectively in human cells. The top-performing variant, OpenCRISPR-1, demonstrated enhanced activity and specificity compared with the native Streptococcus pyogenes Cas9.

Beyond AI-guided module-level inference and design, circuit-level applications remain largely underexplored. 36 Biological circuit behavior emerges from coordinated, dynamic interactions among multiple modules within a network, requiring design frameworks that account for inter-module dependencies such as feedback regulation, crosstalk, and resource competition. 229–232 The first step toward such frameworks lies in extending structure-sequence-function relationships at the component level toward deciphering composition-function relationships. Our lab recently developed a supervised DL framework to characterize the combinatorial regulatory effects of chromatin regulator pairs on transcriptional activity in yeast, underscoring the importance of curated datasets for network-level inference. 233 Building on this direction, a recent study trained a feed-forward neural network (FNN) on a high-throughput library of genetic circuit variants in human cells, enabling composition-to-function prediction across diverse logic-gated architectures. 234 Another notable effort introduced a computational framework that simulates genetic circuit behavior using conservation equation-based numerical modeling integrated with an FNN for rate estimation within a recurrent neural network (RNN)-like architecture. 235 Although this work remains primarily a conceptual in silico simulation with limited biological constraints and no experimental validation, it illustrates the emerging potential of AI for circuit-level inference.

Moving beyond inference, the next challenge lies in generative frameworks capable of designing executable synthetic biological circuits—an ambition not yet fully realized. While interest in <!-- page 9 continues this paragraph | read_via: text-layer --> AI-guided biological circuit design is rapidly growing, most progress remains at the part or module level. Achieving network-level design will require advanced generative AI frameworks capable of jointly optimizing circuit topology and module assignment to achieve defined system behaviors. Topologies must be compact, synthesizable, and capable of executing predictable functions robustly. Biological modules should be rationally distributed across regulatory layers to maximize performance, maintain compatibility, and ensure resource efficiency with minimal host burden. Continued advances in AI for composition-to-function inference, supported by high-quality circuit-level datasets, will be key to driving this direction forward. To date, most circuit-level advances have focused on transcriptional circuits validated in bacterial and yeast systems, while expansion into mammalian synthetic biology and post-transcriptional networks represents the next frontier. Although generative circuit design frameworks remain an open challenge in generative AI-synthetic biology, continuing progress is expected to accelerate the realization of de novo biological circuits capable of executing novel functions across diverse systems.


<!-- page 9 | read_via: text-layer -->

## AI-GUIDED DESIGN OF SYNTHETIC GENOMES

A genome is a complex, DNA-encoded system that orchestrates gene expression and cellular function through the coordinated interplay of DNA, RNA, and proteins. 168,169,187 Its regulatory interactions are highly nonlinear and often long range—enhancers, repressors, and insulators can influence gene expression across distances of up to 100 kb. 185 These interactions also vary across environmental conditions, developmental stages, and cell types. The resulting information space is multimodal and multiscale, encompassing molecular, regulatory, and structural layers that span from local sequence motifs to organism-level organization. AI is well suited to capture such distributed dependencies, which conventional approaches struggle to model. Abundant genomic resources provide a foundation for these efforts, including sequence repositories, genome-based taxonomy databases, and large-scale consortia such as NCBI-Genome, ENCODE, and Genome Taxonomy Database (GTDB). 127,168–170,236–240

Generative AI, which has already reshaped synthetic biology design frameworks for parts and increasingly for modules, is now extending to the genome scale. At the forefront are genomic language models, or genomic foundation models (GFMs), pre-trained on massive genomic datasets. 17 GFMs enable long-range sequence modeling at single-nucleotide resolution, capturing high-dimensional dependencies and the evolutionary grammars that govern genome function. Their learned representations offer predictive power for global patterns of genetic variation and generative capacity at genome-length scales. Although challenges remain in data quality, regulatory modeling, and experimental validation, the convergence of generative AI and genome-scale synthetic biology is rapidly advancing toward the forward design and de novo construction of functional synthetic genomes.

GFMs have evolved rapidly in both scale and architectural sophistication. 17 Analogous to LLMs for protein, RNA, and DNA, most GFMs adopt transformer-based BERT architectures trained with MLM objectives, exemplified by DNABERT and related models. 241–246 Recent developments have extended these frameworks through multi-species training 244 and joint learning of nucleotide and amino acid sequences. 246 Emerging architectures such as Enformer, 185 Hyena and StripedHyena, 247–249 and Mamba 250 further enhance scalability for genome-wide modeling of long-range dependencies while mitigating computational constraints. These advances have substantially expanded pretraining scale and input capacity, enabling models to capture dependencies spanning multiple genes and regulatory domains. 251,252 Although most GFMs focus on predictive and annotation tasks rather than the generative objectives central to this perspective, they establish the representational foundations upon which genome-scale generative modeling is being built.

Generative GFMs represent a major advance for synthetic biology by enabling the de novo construction of genomes with coherent architecture and functional potential. Representative examples include Evo 249 and Evo 2. 253 Evo was pre-trained on extensive collections of prokaryotic and phage genomes, achieving a context length of 131 kb. 249 Without explicit coding-sequence annotations, Evo demonstrated cross-modal predictive performance across DNA, RNA, and protein levels, extending these capabilities to de novo genome design. The model generated contiguous DNA sequences exceeding 1 megabase (Mb), producing synthetic minimal bacterial genomes (∼580 kb) that recapitulated large-scale organization, coding density, and sequence patterns comparable to natural genomes in silico. 254 While this represents a significant milestone for AI-enabled genome-scale synthetic biology, the resulting sequences lacked fine-grained regulatory features, such as conserved marker genes and rRNA operons, and remain to be experimentally validated.

Evo 2 extends this framework through large-scale pretraining across bacteria, archaea, phages, and diverse eukaryotes, with context lengths reaching one million bases. 253 It broadens generative modeling from prokaryotic to eukaryotic systems, supporting the de novo synthesis of genome- and chromosome-scale sequences. Demonstrations include unconstrained generation of complete human mitochondrial genomes (∼16 kb), minimal bacterial genomes (∼580 kb), and entire yeast chromosomes (∼330 kb), each exhibiting in silico similarity to natural counterparts. Evo 2 further integrates regulatory and epigenetic predictors, 185,255 enabling positional control of chromatin accessibility within regulatory regions and illustrating the emerging potential of generative epigenetic modeling. Building on this progress, Evo and Evo 2 were recently fine-tuned on bacteriophage templates to design phage genomes (∼5.4 kb). 256 Experimental validation confirmed successful synthesis and assembly of 285 of 302 designed genomes, with 16 novel phages exhibiting viability and distinct host specificities in E. coli.

Advances in GFMs represent a pivotal step toward genome-scale synthetic biology, enabling the de novo generation of extended DNA sequences that reproduce natural genomic architecture. Yet achieving full biological fidelity remains a central challenge. Current models, though increasingly powerful, have yet to reconcile fine-grained regulatory codes with long-range interactions or to fully capture the context-dependent constraints that shape genome function across cell types and developmental stages. Expanding genomic datasets have facilitated large-scale pretraining but have also introduced curation challenges, including bias toward reference species and <!-- page 10 continues this paragraph | read_via: text-layer --> overrepresentation of non-coding or repetitive regions that obscure rare yet functionally important signals. Consequently, many synthetic sequences, while statistically coherent, still lack complete biological functionality.


<!-- page 10 | read_via: text-layer -->

Experimental validation also remains a major bottleneck. While short synthetic bacteriophage genomes have been successfully designed and validated, 256 comparable success with larger and more complex prokaryotic or eukaryotic genomes has yet to be achieved. Continued progress in generative AI-integrated genome-scale synthetic biology will depend on coordinated advances that address these intertwined biological and technical challenges to realize the full potential of AI-guided genome design.

## NEXT FRONTIERS: DATA, MODELS, AND VALIDATION

Data-centric limitations remain a primary constraint in advancing generative AI-enabled synthetic biology. Mapping molecular features to biological function is essential for achieving functional designs, yet datasets with robust functional annotations remain limited. This scarcity is compounded by issues of data quality, imbalance, and bias. 257–260 Addressing these challenges presents a bidirectional opportunity: AI models trained on functional data can accelerate synthetic biology design, while synthetic biology offers powerful platforms for generating such data. Enabled by high-throughput technologies, synthetic biology now provides molecular tools and design principles to build large-scale programmable libraries and systematically characterize their function, expanding the functionally annotated space beyond naturally evolved biomolecular elements. Coordinated efforts to expand and curate synthetic biological data with comprehensive metadata and inclusive reporting of suboptimal outcomes will be essential. Advances in computational strategies, such as transfer learning, systematic debiasing, reweighting, and experimentally benchmarked data augmentation, can further mitigate data limitations and enhance model adaptation to the synthetic biology design space. 261–266

Ongoing advances in generative modeling are enabling increasingly diverse and realistic biological designs yet remain limited in expanding the synthetic biology toolkit. The explored design space is still narrow, with many de novo designs showing restricted functional performance and limited awareness of biological context. These challenges intensify for higher-order design tasks, including biological circuit-level inference and genome-scale construction, which remain particularly demanding. Continued progress will depend on embedding synthetic biology principles within advanced generative AI frameworks. Supported by high-quality datasets, emerging model innovations, such as contextual transfer learning, 261,265,266 deep reinforcement learning, 267 and guided generation, 110 will accelerate progress toward frameworks capable of incorporating complex synthetic biological contexts. As the biological design space expands, 268 advancing multi-objective design frameworks will be a key frontier. 115,121,269,270

Embedding high-dimensional objectives encompassing function, compatibility, and multiscale interactions within generative frameworks will be critical for navigating complex design landscapes and achieving context-aware synthetic biological designs.

A persistent bottleneck at the intersection of generative AI and synthetic biology lies in post hoc experimental validation. The absence of ground truths for de novo designs complicates assessment through standardized metrics or benchmarking frameworks. In silico evaluation typically provides preliminary guidance, but high model scores often correlate poorly with in vitro or in vivo performance in biological contexts. Experimental validation therefore remains indispensable. As with data generation, this stage presents a bidirectional opportunity in which synthetic biology can lead in developing scalable and programmable validation frameworks. Promising directions include high-throughput functional assays, 271,272 cell-free systems, 222,223 and automated or semi-automated experimental platforms. 273–275 Integrating active learning frameworks could further prioritize informative designs and reduce experimental load. 109,276,277 Coordinated efforts to define validation objectives, establish benchmarks, and curate annotated datasets will be essential. 278,279 Although progress may appear gradual and resource-intensive, sustained investment in rigorous validation frameworks will help establish the foundation on which generative AI-enabled synthetic biology can reliably expand and mature.

## CONCLUDING REMARKS

Traditional approaches to engineering biological components and systems have relied on domain expertise and iterative, labor-intensive experimentation. The integration of generative AI with synthetic biology represents a transformative shift, enabling the creation of novel designs guided by latent principles learned from data. As discussed in this perspective, this convergence has already driven substantial progress, enabling the de novo design and construction of biological parts and systems. Yet the field remains nascent and faces persistent challenges, including the need for high-quality feature-to-function datasets, models enriched with biological context, and scalable experimental validation platforms. These challenges define key opportunities for innovation as both fields continue to evolve. Synthetic biology is uniquely positioned to both shape and benefit from these advances through modular design principles, programmable data generation, and systematic validation pipelines that collectively expand the biological design space. The next frontier lies in generative AI frameworks co-evolving with synthetic biology, advancing a shared capacity to design de novo biological parts and systems with predictable and programmable function. If realized, this generative paradigm powered by next-generation AI could fundamentally redefine the scope and scale of synthetic biology.

## ACKNOWLEDGMENTS

This work was supported by the Wyss Institute for Biologically Inspired Engineering at Harvard University, the Ludwig Center at MIT’s Koch Institute for Integrative Cancer Research, the Air Force Office of Scientific Research (AFOSR) under MURI grant FA9550-22-1-0316, the DARPA Biological Technologies Office (BTO) under grants HR0011-25-3-0119 and HR0011-26-9- E018, and the National Institutes of Health grant 5RC2DK120535-05. N.K. was supported by the Wyss Technology Development Fellowship, and G.D.C. was supported by a postdoctoral fellowship from the Ludwig Center at MIT’s Koch Institute for Integrative Cancer Research.


<!-- page 11 | read_via: text-layer -->

## AUTHOR CONTRIBUTIONS

The conceptualization and writing of this manuscript were conducted by all authors.

## DECLARATION OF INTERESTS

The authors declare no competing interests.

## REFERENCES

1. Khalil, A.S., and Collins, J.J. (2010). Synthetic biology: Applications come of age. Nat. Rev. Genet. 11, 367–379. https://doi.org/10.1038/nrg2775.

2. Gardner, T.S., Cantor, C.R., and Collins, J.J. (2000). Construction of a genetic toggle switch in Escherichia coli. Nature 403, 339–342. https://doi. org/10.1038/35002131.

3. Elowitz, M.B., and Leibler, S. (2000). A synthetic oscillatory network of transcriptional regulators. Nature 403, 335–338. https://doi.org/10. 1038/35002125.

4. Salakhutdinov, R. (2015). Learning Deep Generative Models. Annu. Rev Stat Appl. 2, 361–385. https://doi.org/10.1146/annurev-statistics- 010814-020120.

5. Ruthotto, L., and Haber, E. (2021). An introduction to deep generative modeling. GAMM-Mitteilungen 44, e202100008. https://doi.org/10. 1002/GAMM.202100008.

6. Bengesi, S., El-Sayed, H., Sarker, M.K., Houkpati, Y., Irungu, J., and Oladunni, T. (2024). Advancements in generative AI: comprehensive review of GANs, GPT, autoencoders, diffusion model, and transformers. IEEE Access 12, 69812–69837. https://doi.org/10.1109/ACCESS.2024. 3397775.

7. Greener, J.G., Kandathil, S.M., Moffat, L., and Jones, D.T. (2022). A guide to machine learning for biologists. Nat. Rev. Mol. Cell Biol. 23, 40–55. https://doi.org/10.1038/s41580-021-00407-0.

8. Talaei Khoei, T., Ould Slimane, H., and Kaabouch, N. (2023). Deep learning: systematic review, models, challenges, and research directions. Neural Comput. Appl. 35, 23103–23124. https://doi.org/10.1007/ s00521-023-08957-4.

9. Bishop, C.M., and Bishop, H. (2023). Deep Learning: Foundations and Concepts (Springer Nature).

10. Goodfellow, I., Bengio, Y., and Courville, A. (2016). Deep Learning (MIT Press).

11. Teo, Z.L., Thirunavukarasu, A.J., Elangovan, K., Cheng, H., Moova, P., Soetikno, B., Nielsen, C., Pollreisz, A., Ting, D.S.J., Morris, R.J.T., et al. (2025). Generative artificial intelligence in medicine. Nat. Med. 31, 3270–3282. https://doi.org/10.1038/s41591-025-03983-2.

12. Austin, J., Johnson, D.D., Ho, J., Tarlow, D., and Van Den Berg, R. (2021). Structured Denoising Diffusion Models in Discrete State-Spaces. Advances in Neural Information Processing Systems (NeurIPS 2021) 34, 17981–17993.

13. Ho, J., Jain, A., and Abbeel, P. (2020). Denoising Diffusion Probabilistic Models. Advances in Neural Information Processing Systems (NeurIPS 2020) 33, 6840–6851.

14. Gat, I., Remez, T., Shaul, N., Kreuk, F., Chen, R.T.Q., Synnaeve, G., Adi, Y., and Lipman, Y. (2024). Discrete Flow Matching. Advances in Neural Information Processing Systems (NeurIPS 2024) 37, 133345–133385.

15. Lipman, Y., Chen, R.T.Q., Ben-Hamu, H., Nickel, M., and Le, M. (2023). Flow Matching for Generative Modeling. Preprint at arXiv. https://doi. org/10.48550/arXiv.2210.02747v2.

16. Thirunavukarasu, A.J., Ting, D.S.J., Elangovan, K., Gutierrez, L., Tan, T.F., and Ting, D.S.W. (2023). Large language models in medicine. Nat. Med. 29, 1930–1940. https://doi.org/10.1038/s41591-023-02448-8.

17. Consens, M.E., Dufault, C., Wainberg, M., Forster, D., Karimzadeh, M., Goodarzi, H., Theis, F.J., Moses, A., and Wang, B. (2025). Transformers and genome language models. Nat. Mach. Intell. 7, 346–362. https://doi. org/10.1038/s42256-025-01007-9.

18. Ruffolo, J.A., and Madani, A. (2024). Designing proteins with language models. Nat. Biotechnol. 42, 200–202. https://doi.org/10.1038/s41587- 024-02123-4.

19. Wang, L., Li, X., Zhang, H., Wang, J., Jiang, D., Xue, Z., and Wang, Y. (2025). A Comprehensive Review of Protein Language Models. Preprint at arXiv. https://doi.org/10.48550/arXiv.2502.06881.

20. Nielsen, J., and Keasling, J.D. (2016). Engineering Cellular Metabolism. Cell 164, 1185–1197. https://doi.org/10.1016/J.CELL.2016.02.004.

21. Rai, K., Wang, Y., O’Connell, R.W., Patel, A.B., and Bashor, C.J. (2024). Using machine learning to enhance and accelerate synthetic biology. Curr. Opin. Biomed Eng. 31, 100553. https://doi.org/10.1016/J. COBME.2024.100553.

22. Clark-ElSayed, A., Harrison, I.M., Olsen, M.L., Lazar, J.T., Jewett, M.C., and Ellington, A.D. (2025). LDBT instead of DBTL: combining machine learning and rapid cell-free testing. Nat. Commun. 16, 9782. https:// doi.org/10.1038/s41467-025-65281-2.

23. Strokach, A., and Kim, P.M. (2022). Deep generative modeling for protein design. Curr. Opin. Struct. Biol. 72, 226–236. https://doi.org/10.1016/J. SBI.2021.11.008.

24. Kortemme, T. (2024). De novo protein design-From new structures to programmable functions. Cell 187, 526–544. https://doi.org/10.1016/j. cell.2023.12.028.

25. Khakzad, H., Igashov, I., Schneuing, A., Goverde, C., Bronstein, M., and Correia, B. (2023). A new age in protein design empowered by deep learning. Cell Syst. 14, 925–939. https://doi.org/10.1016/j.cels.2023. 10.006.

26. Notin, P., Rollins, N., Gal, Y., Sander, C., and Marks, D. (2024). Machine learning for functional protein design. Nat. Biotechnol. 42, 216–228. https://doi.org/10.1038/s41587-024-02127-0.

27. Albanese, K.I., Barbe, S., Tagami, S., Woolfson, D.N., and Schiex, T. (2025). Computational protein design. Nat. Rev. Methods Primers 5, 13. https://doi.org/10.1038/s43586-025-00383-1.

28. Chu, A.E., Lu, T., and Huang, P.S. (2024). Sparks of function by de novo protein design. Nat. Biotechnol. 42, 203–215. https://doi.org/10.1038/ s41587-024-02133-2.

29. Bertoline, L.M.F., Lima, A.N., Krieger, J.E., and Teixeira, S.K. (2023). Before and after AlphaFold2: An overview of protein structure prediction. Front. Bioinform. 3, 1120370. https://doi.org/10.3389/fbinf.2023. 1120370.

30. Zhang, J., Lang, M., Zhou, Y., and Zhang, Y. (2023). Predicting RNA structures and functions by artificial intelligence. Trends Genet. S0168-9525(23)00229-9. https://doi.org/10.1016/j.tig.2023.10.001.

31. Li, Z., Gao, E., Zhou, J., Han, W., Xu, X., and Gao, X. (2023). Applications of deep learning in understanding gene regulation. Cell Rep. Methods 3, 100384. https://doi.org/10.1016/J.CRMETH.2022.100384.

32. De Winter, S., Konstantakos, V., and Aerts, S. (2025). Modelling and design of transcriptional enhancers. Nat. Rev. Bioeng. 3, 374–389. https://doi.org/10.1038/S44222-025-00280-Y.

33. Barbadilla-Martı´nez, L., Klaassen, N., van Steensel, B., and de Ridder, J. (2025). Predicting gene expression from DNA sequence using deep learning models. Nat. Rev. Genet. 26, 666–680. https://doi.org/10. 1038/s41576-025-00841-2.

34. Camacho, D.M., Collins, K.M., Powers, R.K., Costello, J.C., and Collins, J.J. (2018). Next-Generation Machine Learning for Biological Networks. Cell 173, 1581–1592. https://doi.org/10.1016/j.cell.2018.05.015.

35. Sapoval, N., Aghazadeh, A., Nute, M.G., Antunes, D.A., Balaji, A., Baraniuk, R., Barberan, C.J., Dannenfelser, R., Dun, C., Edrisi, M., et al. (2022). Current progress and open challenges for applying deep learning across the biosciences. Nat. Commun. 13, 1728. https://doi.org/10. 1038/s41467-022-29268-7.


<!-- page 12 | read_via: text-layer -->

36. Palacios, S., Collins, J.J., and Del Vecchio, D. (2025). Machine learning for synthetic gene circuit engineering. Curr. Opin. Biotechnol. 92, 103263. https://doi.org/10.1016/J.COPBIO.2025.103263.

37. Prasad, K., Cross, R.S., and Jenkins, M.R. (2023). Synthetic biology, genetic circuits and machine learning: a new age of cancer therapy. Mol. Oncol. 17, 946–949. https://doi.org/10.1002/1878-0261.13420.

38. Castillo-Hair, S.M., and Seelig, G. (2022). Machine Learning for Designing Next-Generation mRNA Therapeutics. Acc. Chem. Res. 55, 24–34. https://doi.org/10.1021/acs.accounts.1c00621.

39. Imani, S., Li, X., Chen, K., Maghsoudloo, M., Jabbarzadeh Kaboli, P., Hashemi, M., Khoushab, S., and Li, X. (2024). Computational biology and artificial intelligence in mRNA vaccine design for cancer immunotherapy. Front. Cell. Infect. Microbiol. 14, 1501010. https://doi.org/10.3389/fcimb. 2024.1501010.

40. Eraslan, G., Avsec, Z., Gagneur, J., and Theis, F.J. (2019). Deep learning: new computational modelling techniques for genomics. Nat. Rev. Genet. 20, 389–403. https://doi.org/10.1038/s41576-019-0122-6.

41. Muzio, G., O’Bray, L., and Borgwardt, K. (2021). Biological network analysis with deep learning. Brief. Bioinform. 22, 1515–1530. https://doi.org/ 10.1093/BIB/BBAA257.

42. Kim, G.B., Kim, W.J., Kim, H.U., and Lee, S.Y. (2020). Machine learning applications in systems metabolic engineering. Curr. Opin. Biotechnol. 64, 1–9. https://doi.org/10.1016/J.COPBIO.2019.08.010.

43. Faulon, J.L., and Faure, L. (2021). In silico, in vitro, and in vivo machine learning in synthetic biology and metabolic engineering. Curr. Opin. Chem. Biol. 65, 85–92. https://doi.org/10.1016/J.CBPA.2021.06.002.

44. Lawson, C.E., Martı´, J.M., Radivojevic, T., Jonnalagadda, S.V.R., Gentz, R., Hillson, N.J., Peisert, S., Kim, J., Simmons, B.A., Petzold, C.J., et al. (2021). Machine learning for metabolic engineering: A review. Metab. Eng. 63, 34–60. https://doi.org/10.1016/J.YMBEN.2020.10.005.

45. Jang, W.D., Kim, G.B., Kim, Y., and Lee, S.Y. (2022). Applications of artificial intelligence to enzyme and pathway design for metabolic engineering. Curr. Opin. Biotechnol. 73, 101–107. https://doi.org/10.1016/J.COPBIO.2021.07.024.

46. Cheng, Y., Bi, X., Xu, Y., Liu, Y., Li, J., Du, G., Lv, X., and Liu, L. (2023). Machine learning for metabolic pathway optimization: A review. Comput. Struct. Biotechnol. J. 21, 2381–2393. https://doi.org/10.1016/J.CSBJ. 2023.03.045.

47. Yu, T., Boob, A.G., Volk, M.J., Liu, X., Cui, H., and Zhao, H. (2023). Machine learning-enabled retrobiosynthesis of molecules. Nat. Catal. 6, 137–151. https://doi.org/10.1038/s41929-022-00909-w.

48. Gricourt, G., Meyer, P., Duigou, T., and Faulon, J.L. (2024). Artificial Intelligence Methods and Models for Retro-Biosynthesis: A Scoping Review. ACS Synth. Biol. 13, 2276–2294. https://doi.org/10.1021/ACSSYNBIO. 4C00091.

49. Apweiler, R., Bairoch, A., Wu, C.H., Barker, W.C., Boeckmann, B., Ferro, S., Gasteiger, E., Huang, H., Lopez, R., Magrane, M., et al. (2004). UniProt: the Universal Protein knowledgebase. Nucleic Acids Res. 32, D115–D119. https://doi.org/10.1093/NAR/GKH131.

50. Berman, H.M., Westbrook, J., Feng, Z., Gilliland, G., Bhat, T.N., Weissig, H., Shindyalov, I.N., and Bourne, P.E. (2000). The Protein Data Bank. Nucleic Acids Res. 28, 235–242. https://doi.org/10.1093/NAR/28.1.235.

51. Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M., Ronneberger, O., Tunyasuvunakool, K., Bates, R., Zı´dek, A., Potapenko, A., et al. (2021). Highly accurate protein structure prediction with AlphaFold. Nature 596, 583–589. https://doi.org/10.1038/s41586-021-03819-2.

52. Wayment-Steele, H.K., Ojoawo, A., Otten, R., Apitz, J.M., Pitsawong, W., Ho¨ mberger, M., Ovchinnikov, S., Colwell, L., and Kern, D. (2024). Predicting multiple conformations via sequence clustering and AlphaFold2. Nature 625, 832–839. https://doi.org/10.1038/s41586-023-06832-9.

53. Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T., Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A.J., Bambrick, J., et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 630, 493–500. https://doi.org/10.1038/s41586-024-07487-w.

54. Du, Z., Su, H., Wang, W., Ye, L., Wei, H., Peng, Z., Anishchenko, I., Baker, D., and Yang, J. (2021). The trRosetta server for fast and accurate protein structure prediction. Nat. Protoc. 16, 5634–5651. https://doi.org/10. 1038/s41596-021-00628-9.

55. Baek, M., Dimaio, F., Anishchenko, I., Dauparas, J., Ovchinnikov, S., Lee, G.R., Wang, J., Cong, Q., Kinch, L.N., Schaeffer, R.D., et al. (2021). Accurate prediction of protein structures and interactions using a three-track neural network. Science 373, 871–876. https://doi.org/10.1126/science.abj8754.

56. Anishchenko, I., Pellock, S.J., Chidyausiku, T.M., Ramelot, T.A., Ovchinnikov, S., Hao, J., Bafna, K., Norn, C., Kang, A., Bera, A.K., et al. (2021). De novo protein design by deep network hallucination. Nature 600, 547–552. https://doi.org/10.1038/s41586-021-04184-w.

57. Wang, J., Lisanza, S., Juergens, D., Tischer, D., Watson, J.L., Castro, K.M., Ragotte, R., Saragovi, A., Milles, L.F., Baek, M., et al. (2022). Scaffolding protein functional sites using deep learning. Science 377, 387–394. https://doi.org/10.1126/science.abn2100.

58. Gainza, P., Sverrisson, F., Monti, F., Rodola`, E., Boscaini, D., Bronstein, M.M., and Correia, B.E. (2020). Deciphering interaction fingerprints from protein molecular surfaces using geometric deep learning. Nat. Methods 17, 184–192. https://doi.org/10.1038/s41592-019-0666-6.

59. Marchand, A., Buckley, S., Schneuing, A., Pacesa, M., Elia, M., Gainza, P., Elizarova, E., Neeser, R.M., Lee, P.W., Reymond, L., et al. (2025). Targeting protein–ligand neosurfaces with a generalizable deep learning tool. Nature 639, 522–531. https://doi.org/10.1038/s41586-024- 08435-4.

60. Gainza, P., Wehrle, S., Van Hall-Beauvais, A., Marchand, A., Scheck, A., Harteveld, Z., Buckley, S., Ni, D., Tan, S., Sverrisson, F., et al. (2023). De novo design of protein interactions with learned surface fingerprints. Nature 617, 176–184. https://doi.org/10.1038/s41586-023-05993-x.

61. Dauparas, J., Anishchenko, I., Bennett, N., Bai, H., Ragotte, R.J., Milles, L.F., Wicky, B.I.M., Courbet, A., de Haas, R.J.D., Bethel, N., et al. (2022). Robust deep learning-based protein sequence design using ProteinMPNN. Science 378, 49–56. https://doi.org/10.1126/science. add2187.

62. Dauparas, J., Lee, G.R., Pecoraro, R., An, L., Anishchenko, I., Glasscock, C., and Baker, D. (2025). Atomic context-conditioned protein sequence design using LigandMPNN. Nat. Methods 22, 717–723. https://doi.org/ 10.1038/s41592-025-02626-1.

63. Chu, A.E., Kim, J., Cheng, L., El Nesr, G.E., Xu, M., Shuai, R.W., and Huang, P.S. (2024). An all-atom protein generative model. Proc. Natl. Acad. Sci. USA 121, e2311500121. https://doi.org/10.1073/PNAS. 2311500121.

64. Lin, Y., Lee, M., Zhang, Z., and AlQuraishi, M. (2024). Out of Many, One: Designing and Scaffolding Proteins at the Scale of the Structural Universe with Genie 2. Preprint at arXiv. https://doi.org/10.48550/arXiv. 2405.15489.

65. Watson, J.L., Juergens, D., Bennett, N.R., Trippe, B.L., Yim, J., Eisenach, H.E., Ahern, W., Borst, A.J., Ragotte, R.J., Milles, L.F., et al. (2023). De novo design of protein structure and function with RFdiffusion. Nature 620, 1089–1100. https://doi.org/10.1038/s41586-023-06415-8.

66. Lee, J.S., Kim, J., and Kim, P.M. (2023). Score-based generative modeling for de novo protein design. Nat Comput. Sci. 3, 382–392. https://doi.org/10.1038/s43588-023-00440-3.

67. Ingraham, J.B., Baranov, M., Costello, Z., Barber, K.W., Wang, W., Ismail, A., Frappier, V., Lord, D.M., Ng-Thow-Hing, C., Van Vlack, E.R., et al. (2023). Illuminating protein space with a programmable generative model. Nature 623, 1070–1078. https://doi.org/10.1038/s41586-023- 06728-8.

68. Yim, J., Trippe, B.L., De Bortoli, V., Mathieu, E., Doucet, A., Barzilay, R., and Jaakkola, T. (2023). SE(3) diffusion model with application to protein backbone generation. Proceedings of the 40th International Conference on Machine Learning (ICMR 2023) PMLR 202, 40001–40039.

69. Wu, K.E., Yang, K.K., van den Berg, R., Alamdari, S., Zou, J.Y., Lu, A.X., and Amini, A.P. (2024). Protein structure generation via folding diffusion. Nat. Commun. 15, 1059. https://doi.org/10.1038/s41467-024-45051-2.


<!-- page 13 | read_via: text-layer -->

70. Jendrusch, M., and Korbel, J.O. (2025). Efficient protein structure generation with sparse denoising models. Nat. Mach. Intell. 7, 1429–1445. https://doi.org/10.1038/s42256-025-01100-z.

71. Luo, S., Su, Y., Peng, X., Wang, S., Peng, J., and Ma, J. (2022). Antigen-Specific Antibody Design and Optimization with Diffusion-Based Generative Models for Protein Structures. Advances in Neural Information Processing Systems (NeurIPS 2022) 35, 9754–9767.

72. Lin, H., Zhang, O., Li, S., Huang, Y., Wu, L., Chen, Z., and Li, S.Z. (2023). Functional-Group-Based Diffusion for Pocket-Specific Molecule Generation and Elaboration. Advances in Neural Information Processing Systems (NeurIPS 2023) 36, 34603–34626.

73. Lin, Y., and AlQuraishi, M. (2023). Generating Novel, Designable, and Diverse Protein Structures by Equivariantly Diffusing Oriented Residue Clouds. Proceedings of the 40th International Conference on Machine Learning (ICML 2023) PMLR 202, 20978–21002.

74. Bennett, N.R., Watson, J.L., Ragotte, R.J., Borst, A.J., See, D.L., Weidle, C., Biswas, R., Yu, Y., Shrock, E.L., Ault, R., et al. (2025). Atomically accurate de novo design of antibodies with RFdiffusion. Nature 649, 183–193. https://doi.org/10.1038/s47586-0.25-09721-5.

75. Va´ zquez Torres, S., Leung, P.J.Y., Venkatesh, P., Lutz, I.D., Hink, F., Huynh, H.H., Becker, J., Yeh, A.H.W., Juergens, D., Bennett, N.R., et al. (2024). De novo design of high-affinity binders of bioactive helical peptides. Nature 626, 435–442. https://doi.org/10.1038/s41586-023- 06953-1.

76. Yan, J., Cui, Z., Yan, W., Chen, Y., Pu, M., Li, S., and Ye, S. (2025). Robust and Reliable de novo Protein Design: A Flow-Matching-Based Protein Generative Model Achieves Remarkably High Success Rates. Preprint at bioRxiv. https://doi.org/10.1101/2025.04.29.651154.

77. Yim, J., Campbell, A., Foong, A.Y.K., Gastegger, M., Jime´ nez-Luna, J., Lewis, S., Satorras, V.G., Veeling, B.S., Barzilay, R., Jaakkola, T., et al. (2023). Fast Protein Backbone Generation with SE(3) flow matching. Preprint at arXiv. https://doi.org/10.48550/arXiv.2310.05297.

78. Bose, A., Akhound-Sadegh, T., Huguet, G., Fatras, K., Rector-Brooks, J., Liu, C.H., Nica, A.C., Korablyov, M., Bronstein, M., and Tong, A. (2024). SE(3)-Stochastic Flow Matching for Protein Backbone Generation. In Proceedings of the 12th International Conference on Learning Representations (ICLR 2024).

79. Lauko, A., Pellock, S.J., Sumida, K.H., Anishchenko, I., Juergens, D., Ahern, W., Jeung, J., Shida, A.F., Hunt, A., Kalvet, I., et al. (2025). Computational design of serine hydrolases. Science 388, eadu2454. https://doi. org/10.1126/SCIENCE.ADU2454.

80. Glasscock, C.J., Pecoraro, R.J., McHugh, R., Doyle, L.A., Chen, W., Boivin, O., Lonnquist, B., Na, E., Politanska, Y., Haddox, H.K., et al. (2025). Computational design of sequence-specific DNA-binding proteins. Nat. Struct. Mol. Biol. 32, 2252–2261. https://doi.org/10.1038/s41594-025- 01669-4.

81. Huang, B., Abedi, M., Ahn, G., Coventry, B., Sappington, I., Tang, C., Wang, R., Schlichthaerle, T., Zhang, J.Z., Wang, Y., et al. (2024). Designed endocytosis-inducing proteins degrade targets and amplify signals. Nature 638, 796–804. https://doi.org/10.1038/s41586-024- 07948-2.

82. Pacesa, M., Nickel, L., Schellhaas, C., Schmidt, J., Pyatova, E., Kissling, L., Barendse, P., Choudhury, J., Kapoor, S., Alcaraz-Serna, A., et al. (2025). One-shot design of functional protein binders with BindCraft. Nature 646, 483–492. https://doi.org/10.1038/s41586-025-09429-6.

83. Ferruz, N., and Ho¨ cker, B. (2022). Controllable protein design with language models. Nat. Mach. Intell. 4, 521–532. https://doi.org/10.1038/ s42256-022-00499-z.

84. Bepler, T., and Berger, B. (2021). Learning the protein language: Evolution, structure, and function. Cell Syst. 12, 654–669.e3. https://doi.org/ 10.1016/j.cels.2021.05.017.

85. Ofer, D., Brandes, N., and Linial, M. (2021). The language of proteins: NLP, machine learning & protein sequences. Comput. Struct. Biotechnol. J. 19, 1750–1758. https://doi.org/10.1016/J.CSBJ.2021.03.022.

86. Elnaggar, A., Heinzinger, M., Dallago, C., Rehawi, G., Wang, Y., Jones, L., Gibbs, T., Feher, T., Angerer, C., Steinegger, M., et al. (2022). ProtTrans: Toward Understanding the Language of Life Through Self-Supervised Learning. IEEE Trans. Pattern Anal. Mach. Intell. 44, 7112–7127. https://doi.org/10.1109/TPAMI.2021.3095381.

87. Behjati, A., Zare-Mirakabad, F., Arab, S.S., and Nowzari-Dalini, A. (2022). Protein sequence profile prediction using ProtAlbert transformer. Comput. Biol. Chem. 99, 107717. https://doi.org/10.1016/J.COMPBIOLCHEM.2022.107717.

88. Brandes, N., Ofer, D., Peleg, Y., Rappoport, N., and Linial, M. (2022). ProteinBERT: a universal deep-learning model of protein sequence and function. Bioinformatics 38, 2102–2110. https://doi.org/10.1093/BIOINFORMATICS/BTAC020.

89. Rives, A., Meier, J., Sercu, T., Goyal, S., Lin, Z., Liu, J., Guo, D., Ott, M., Zitnick, C.L., Ma, J., et al. (2021). Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences. Proc. Natl. Acad. Sci. USA 118, e2016239118. https://doi. org/10.1073/PNAS.2016239118.

90. Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W., Smetanin, N., Verkuil, R., Kabeli, O., Shmueli, Y., et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. Science 379, 1123–1130. https://doi.org/10.1126/SCIENCE.ADE2574.

91. Hayes, T., Rao, R., Akin, H., Sofroniew, N.J., Oktay, D., Lin, Z., Verkuil, R., Tran, V.Q., Deaton, J., Wiggert, M., et al. (2025). Simulating 500 million years of evolution with a language model. Science 387, 850–858. https://doi.org/10.1126/SCIENCE.ADS0018.

92. Nijkamp, E., Ruffolo, J.A., Weinstein, E.N., Naik, N., and Madani, A. (2023). ProGen2: Exploring the boundaries of protein language models. Cell Syst. 14, 968–978.e3. https://doi.org/10.1016/j.cels.2023.10.002.

93. Madani, A., Krause, B., Greene, E.R., Subramanian, S., Mohr, B.P., Holton, J.M., Olmos, J.L., Xiong, C., Sun, Z.Z., Socher, R., et al. (2023). Large language models generate functional protein sequences across diverse families. Nat. Biotechnol. 41, 1099–1106. https://doi.org/10.1038/ s41587-022-01618-2.

94. Bhatnagar, A., Jain, S., Beazer, J., Curran, S.C., Hoffnagle, A.M., Ching, K.S., Martyn, M., Nayfach, S., Ruffolo, J.A., and Madani, A. (2025). Scaling Unlocks Broader Generation and Deeper Functional Understanding of Proteins. Preprint at bioRxiv. https://doi.org/10.1101/2025. 04.15.649055.

95. Hesslow, D., Zanichelli, N.O., Notin, P., Poli, I., and Marks, D. (2022). RITA: a Study on Scaling Up Generative Protein Sequence Models. Preprint at arXiv. https://doi.org/10.48550/arXiv.2205.05789.

96. Moffat, L., Kandathil, S.M., and Jones, D.T. (2022). Design in the DARK: Learning Deep Generative Models for De Novo Protein Design. Preprint at bioRxiv. https://doi.org/10.1101/2022.01.27.478087.

97. Shrestha, P., Kandel, J., Tayara, H., and Chong, K.T. (2024). Post-translational modification prediction via prompt-based fine-tuning of a GPT-2 model. Nat. Commun. 15, 6699. https://doi.org/10.1038/s41467-024- 51071-9.

98. Ferruz, N., Schmidt, S., and Ho¨ cker, B. (2022). ProtGPT2 is a deep unsupervised language model for protein design. Nat. Commun. 13, 4348. https://doi.org/10.1038/s41467-022-32007-7.

99. Chen, B., Cheng, X., Li, P., Geng, Y.A., Gong, J., Li, S., Bei, Z., Tan, X., Wang, B., Zeng, X., et al. (2025). xTrimoPGLM: unified 100-billion-parameter pretrained transformer for deciphering the language of proteins. Nat. Methods 22, 1028–1039. https://doi.org/10.1038/s41592-025-02636-z.

100. Alamdari, S., Thakkar, N., van den Berg, R., Tenenholtz, N., Strome, R., Moses, A.M., Lu, A.X., Fusi, N., Amini, A.P., and Yang, K.K. (2024). Protein generation with evolutionary diffusion: sequence is all you need. Preprint at bioRxiv. https://doi.org/10.1101/2023.09.11.556673.

101. Wang, X., Zheng, Z., Ye, F., Xue, D., Huang, S., and Gu, Q. (2024). Diffusion Language Models Are Versatile Protein Learners. Proceedings of the 41st International Conference on Machine Learning (ICML 24) PMLR 235, 52309–52333.

102. Sahoo, S.S., Arriola, M., Schiff, Y., Gokaslan, A., Marroquin, E., Chiu, J.T., Rush, A., and Kuleshov, V. (2024). Simple and Effective Masked Diffusion Language Models. Advances in Neural Information Processing Systems (NeurIPS 2024) 37, 130136–130184.


<!-- page 14 | read_via: text-layer -->

103. Peng, F.Z., Wang, C., Chen, T., Schussheim, B., Vincoff, S., and Chatterjee, P. (2025). PTM-Mamba: a PTM-aware protein language model with bidirectional gated Mamba blocks. Nat. Methods 22, 945–949. https:// doi.org/10.1038/s41592-025-02656-9.

104. Vincoff, S., Goel, S., Kholina, K., Pulugurta, R., Vure, P., and Chatterjee, P. (2025). FusOn-pLM: a fusion oncoprotein-specific language model via adjusted rate masking. Nat. Commun. 16, 1436. https://doi.org/10.1038/ s41467-025-56745-6.

105. Chen, L.T., Pulugurta, R., Vure, P., and Chatterjee, P. (2025). DPAC: Prediction and Design of Protein-DNA Interactions via Sequence-Based Contrastive Learning. Preprint at bioRxiv. https://doi.org/10.1101/2025. 05.14.654102.

106. Chen, T., Vure, P., Pulugurta, R., and Chatterjee, P. (2024). AMP-Diffusion: Integrating Latent Diffusion with Protein Language Models for Antimicrobial Peptide Generation. Preprint at bioRxiv. https://doi.org/10. 1101/2024.03.03.583201.

107. Brixi, G., Ye, T., Hong, L., Wang, T., Monticello, C., Lopez-Barbosa, N., Vincoff, S., Yudistyra, V., Zhao, L., Haarer, E., et al. (2023). SaLT&PepPr is an interface-predicting language model for designing peptide-guided protein degraders. Commun. Biol. 6, 1081. https://doi.org/10.1038/ s42003-023-05464-z.

108. Bhat, S., Palepu, K., Hong, L., Mao, J., Ye, T., Iyer, R., Zhao, L., Chen, T., Vincoff, S., Watson, R., et al. (2025). De novo design of peptide binders to conformationally diverse targets with contrastive language modeling. Sci. Adv. 11, eadr8638. https://doi.org/10.1126/SCIADV.ADR8638.

109. Jiang, K., Yan, Z., Di Bernardo, M. Di, Sgrizzi, S.R., Villiger, L., Kayabolen, A., Kim, B.J., Carscadden, J.K., Hiraizumi, M., Nishimasu, H., et al. (2025). Rapid in silico directed evolution by a protein language model with EVOLVEpro. Science 387, eadr6006. https://doi.org/10.1126/SCIENCE.ADR6006.

110. Nisonoff, H., Xiong, J., Allenspach, S., and Listgarten, J. (2025). Unlocking Guidance for Discrete State-Space Diffusion and Flow Models. In Proceedings of the 13th International Conference on Learning Representations (ICLR 2025).

111. Peng, F.Z., Bezemek, Z., Patel, S., Rector-Brooks, J., Yao, S., Bose, A.J., Tong, A., and Chatterjee, P. (2025). Path Planning for Masked Diffusion Model Sampling. Preprint at arXiv. https://doi.org/10.48550/arXiv.2502. 03540v4.

112. Rector-Brooks, J., Hasan, M., Peng, Z., Quinn, Z., Liu, C., Mittal, S., Dziri, N., Bronstein, M., Bengio, Y., Chatterjee, P., et al. (2025). Steering Masked Discrete Diffusion Models via Discrete Denoising Posterior Prediction. In Proceedings of the 13th International Conference on Learning Representations (ICLR 2025).

113. Lisanza, S.L., Gershon, J.M., Tipps, S.W.K., Sims, J.N., Arnoldt, L., Hendel, S.J., Simma, M.K., Liu, G., Yase, M., Wu, H., et al. (2025). Multistate and functional protein design using RoseTTAFold sequence space diffusion. Nat. Biotechnol. 43, 1288–1298. https://doi.org/10.1038/s41587- 024-02395-w.

114. Gruver, N., Stanton, S., Frey, N., Rudner, T.G.J., Hotzel, I., Lafrance-Vanasse, J., Rajpal, A., Cho, K., and Wilson, A.G. (2023). Protein Design with Guided Discrete Diffusion. Advances in Neural Information Processing Systems (NeurIPS 2023) 36, 12489–12517.

115. Tang, S., Zhang, Y., and Chatterjee, P. (2025). PepTune: De Novo Generation of Therapeutic Peptides with Multi-objective-Guided Discrete Diffusion. Proceedings of the 42th International Conference on Machine Learning (ICML 2025).

116. Goel, S., Schray, P.M., Zhang, Y., Vincoff, S., Kratochvil, H.T., and Chatterjee, P. (2025). Token-Level Guided Discrete Diffusion for Membrane Protein Design. Preprint at arXiv. https://doi.org/10.48550/arXiv.2410. 16735v2.

117. Meshchaninov, V., Strashnov, P., Shevtsov, A., Nikolaev, F., Ivanisenko, N., Kardymon, O., and Vetrov, D. (2025). Diffusion on language model encodings for protein sequence generation. In Proceedings of the 42th International Conference on Machine Learning (ICML 2025).

118. Liu, S., Li, Y., Li, Z., Gitter, A., Zhu, Y., Lu, J., Xu, Z., Nie, W., Ramanathan, A., Xiao, C., et al. (2025). A Text-Guided Protein Design Framework. Nat. Mach. Intell. 7, 580–591. https://doi.org/10.1038/s42256-025-01011-z.

119. Campbell, A., Yim, J., Barzilay, R., Rainforth, T., and Jaakkola, T. (2024). Generative Flows on Discrete State-Spaces: Enabling Multimodal Flows with Applications to Protein Co-design. Preprint at arXiv. https://doi.org/ 10.48550/arXiv.2402.04997v2.

120. Yang, S., Ju, L., Cheng, P., Zhou, J.L., Cai, Y., and Feng, D. (2025). Co-design protein sequence and structure in discrete space via generative flow. Bioinformatics 41, btaf248. https://doi.org/10.1093/BIOINFORMATICS/BTAF248.

121. Chen, T., Zhang, Y., Tang, S., and Chatterjee, P. (2025). Multi-objective-Guided Discrete Flow Matching for Controllable Biological Sequence Design. Preprint at arXiv. https://doi.org/10.48550/arXiv.2505.07086.

122. Hwang, H., Jeon, H., Yeo, N., and Baek, D. (2024). Big data and deep learning for RNA biology. Exp. Mol. Med. 56, 1293–1321. https://doi. org/10.1038/s12276-024-01243-w.

123. Ontiveros-Palacios, N., Cooke, E., Nawrocki, E.P., Triebel, S., Marz, M., Rivas, E., Griffiths-Jones, S., Petrov, A.I., Bateman, A., and Sweeney, B. (2025). Rfam 15: RNA families database in 2025. Nucleic Acids Res. 53, D258–D267. https://doi.org/10.1093/NAR/GKAE1023.

124. RNAcentral Consortium, Petrov, A.I., Kay, S.J.E., Kalvari, I., Howe, K.L., Gray, K.A., Bruford, E.A., Kersey, P.J., Cochrane, G., Finn, R.D., et al. (2017). RNAcentral: a comprehensive database of non-coding RNA sequences. Nucleic Acids Res. 45, D128–D134. https://doi.org/10.1093/ NAR/GKW1008.

125. RNAcentral Consortium (2021). RNAcentral 2021: secondary structure integration, improved sequence search and new member databases. Nucleic Acids Res. 49, D212–D220. https://doi.org/10.1093/NAR/ GKAA921.

126. RNAcentral Consortium (2026). RNAcentral in 2026: Genes and literature integration. Nucleic Acids Res. 54, D303–D313. https://doi.org/10.1093/ nar/gkaf1329.

127. O’Leary, N.A., Wright, M.W., Brister, J.R., Ciufo, S., Haddad, D., McVeigh, R., Rajput, B., Robbertse, B., Smith-White, B., Ako-Adjei, D., et al. (2016). Reference sequence (RefSeq) database at NCBI: current status, taxonomic expansion, and functional annotation. Nucleic Acids Res. 44, D733–D745. https://doi.org/10.1093/NAR/GKV1189.

128. Jovic, D., Liang, X., Zeng, H., Lin, L., Xu, F., and Luo, Y. (2022). Single-cell RNA sequencing technologies and applications: A brief overview. Clin. Transl. Med. 12, e694. https://doi.org/10.1002/CTM2.694.

129. Wang, J., Fan, Y., Hong, L., Hu, Z., and Li, Y. (2025). Deep learning for RNA structure prediction. Curr. Opin. Struct. Biol. 91, 102991. https:// doi.org/10.1016/J.SBI.2025.102991.

130. Budnik, M., Wawrzyniak, J., Grala, Ł., Kadzi nski, M., and Szo´ stak, N. (2024). Deep dive into RNA: a systematic literature review on RNA structure prediction using machine learning methods. Artif. Intell. Rev. 57, 1–41. https://doi.org/10.1007/S10462-024-10910-3.

131. Zhang, S., Li, J., and Chen, S.J. (2024). Machine learning in RNA structure prediction: Advances and challenges. Biophys. J. 123, 2647–2657. https://doi.org/10.1016/J.BPJ.2024.01.026.

132. Sample, P.J., Wang, B., Reid, D.W., Presnyak, V., McFadyen, I.J., Morris, D.R., and Seelig, G. (2019). Human 5′ UTR design and variant effect prediction from a massively parallel translation assay. Nat. Biotechnol. 37, 803–809. https://doi.org/10.1038/s41587-019-0164-5.

133. Wayment-Steele, H.K., Kladwang, W., Watkins, A.M., Kim, D.S., Tunguz, B., Reade, W., Demkin, M., Romano, J., Wellington-Oguri, R., Nicol, J.J., et al. (2022). Deep learning models for predicting RNA degradation via dual crowdsourcing. Nat. Mach. Intell. 4, 1174–1184. https://doi.org/ 10.1038/s42256-022-00571-8.

134. Liu, H., Jian, Y., Zeng, C., and Zhao, Y. (2025). RNA-protein interaction prediction using network-guided deep learning. Commun. Biol. 8, 247. https://doi.org/10.1038/s42003-025-07694-9.

135. Jha, A., Gazzara, M.R., and Barash, Y. (2017). Integrative deep models for alternative splicing. Bioinformatics 33, i274–i282. https://doi.org/10. 1093/BIOINFORMATICS/BTX268.

136. Jaganathan, K., Kyriazopoulou Panagiotopoulou, S., McRae, J.F., Darbandi, S.F., Knowles, D., Li, Y.I., Kosmicki, J.A., Arbelaez, J., Cui, W., Schwartz, G.B., et al. (2019). Predicting Splicing from Primary Sequence <!-- page 15 continues this paragraph | read_via: text-layer --> with Deep Learning. Cell 176, 535–548.e24. https://doi.org/10.1016/J. CELL.2018.12.015.


<!-- page 15 | read_via: text-layer -->

137. Wen, M., Cong, P., Zhang, Z., Lu, H., and Li, T. (2018). DeepMirTar: a deep-learning approach for predicting human miRNA targets. Bioinformatics 34, 3781–3787. https://doi.org/10.1093/BIOINFORMATICS/ BTY424.

138. Xiong, H.Y., Alipanahi, B., Lee, L.J., Bretschneider, H., Merico, D., Yuen, R.K.C., Hua, Y., Gueroussov, S., Najafabadi, H.S., Hughes, T.R., et al. (2015). The human splicing code reveals new insights into the genetic determinants of disease. Science 347, 1254806. https://doi.org/10.1126/ SCIENCE.1254806.

139. Runge, F., and Hutter, F. (2025). Machine Learning for RNA Design: LEARNA. Methods Mol. Biol. 2847, 63–93. https://doi.org/10.1007/978- 1-0716-4079-1_5.

140. Wong, F., He, D., Krishnan, A., Hong, L., Wang, A.Z., Wang, J., Hu, Z., Omori, S., Li, A., Rao, J., et al. (2024). Deep generative design of RNA aptamers using structural predictions. Nat Comput. Sci. 4, 829–839. https:// doi.org/10.1038/s43588-024-00720-6.

141. Joshi, C.K., Jamasb, A.R., Vin˜ as, R., Harris, C., Mathis, S.V., Morehead, A., Anand, R., and Lio`, P. (2025). gRNAde: Geometric Deep Learning for 3D RNA inverse design. Preprint at bioRxiv. https://doi.org/10.1101/ 2024.03.31.587283.

142. Shen, T., Hu, Z., Sun, S., Liu, D., Wong, F., Wang, J., Chen, J., Wang, Y., Hong, L., Xiao, J., et al. (2024). Accurate RNA 3D structure prediction using a language model-based deep learning approach. Nat. Methods 21, 2287–2298. https://doi.org/10.1038/s41592-024-02487-0.

143. Huang, K., Yang, Y., Fu, K., Chu, Y., Cong, L., and Wang, M. (2024). Latent Diffusion Models for Controllable RNA Sequence Generation. Preprint at arXiv. https://doi.org/10.48550/arXiv.2409.09828.

144. Huang, H., Lin, Z., He, D., Hong, L., and Li, Y. (2024). RiboDiffusion: tertiary structure-based RNA inverse folding with generative diffusion models. Bioinformatics 40, i347–i356. https://doi.org/10.1093/BIOINFORMATICS/BTAE259.

145. Hou, D., Zhang, S., Ma, M., Lin, H., Wan, Z., Zhao, H., Zhou, R., He, X., Wei, X., Ju, D., et al. (2025). A Hyperbolic Discrete Diffusion 3D RNA Inverse Folding Model for Functional RNA Design. J. Chem. Inf. Model. 65, 6568–6584. https://doi.org/10.1021/ACS.JCIM.5C00527.

146. Nori, D., and Jin, W. (2024). RNAFlow: RNA Structure & Sequence Design via Inverse Folding-Based Flow Matching. Preprint at arXiv. https://doi. org/10.48550/arXiv.2405.18768.

147. Abir, A.R., and Zhang, L. (2025). RNA-EFM: Energy-based flow matching for protein-conditioned RNA sequence-structure co-design. Bioinform. Adv. 5, vbaf258. https://doi.org/10.1093/bioadv/vbaf258.

148. Iwano, N., Adachi, T., Aoki, K., Nakamura, Y., and Hamada, M. (2022). Generative aptamer discovery using RaptGen. Nat Comput. Sci. 2, 378–386. https://doi.org/10.1038/s43588-022-00249-6.

149. Sumi, S., Hamada, M., and Saito, H. (2024). Deep generative design of RNA family sequences. Nat. Methods 21, 435–443. https://doi.org/10. 1038/s41592-023-02148-8.

150. Riley, A.T., Robson, J.M., Ulanova, A., and Green, A.A. (2025). Generative and predictive neural networks for the design of functional RNA molecules. Nat. Commun. 16, 4155. https://doi.org/10.1038/s41467-025- 59389-8.

151. Castillo-Hair, S., Fedak, S., Wang, B., Linder, J., Havens, K., Certo, M., and Seelig, G. (2024). Optimizing 5′ UTRs for mRNA-delivered gene editing using deep learning. Nat. Commun. 15, 5284. https://doi.org/10. 1038/s41467-024-49508-2.

152. Akiyama, M., and Sakakibara, Y. (2022). Informative RNA base embedding for RNA structural alignment and clustering by deep representation learning. NAR Genom. Bioinform. 4, lqac012. https://doi.org/10.1093/ NARGAB/LQAC012.

153. Zhang, Y., Lang, M., Jiang, J., Gao, Z., Xu, F., Litfin, T., Chen, K., Singh, J., Huang, X., Song, G., et al. (2024). Multiple sequence alignment-based RNA language model and its application to structural inference. Nucleic Acids Res. 52, e3. https://doi.org/10.1093/NAR/GKAD1031.

154. Yang, Y., Li, G., Pang, K., Cao, W., Zhang, Z., and Li, X. (2024). Deciphering 3′ UTR Mediated Gene Regulation Using Interpretable Deep Representation Learning. Adv. Sci. 11, e2407013. https://doi.org/10.1002/ ADVS.202407013.

155. Li, S., Noroozizadeh, S., Moayedpour, S., Kogler-Anele, L., Xue, Z., Zheng, D., Montoya, F.U., Agarwal, V., Bar-Joseph, Z., and Jager, S. (2025). mRNA-LM: full-length integrated SLM for mRNA analysis. Nucleic Acids Res. 53, gkaf044. https://doi.org/10.1093/NAR/GKAF044.

156. Chu, Y., Yu, D., Li, Y., Huang, K., Shen, Y., Cong, L., Zhang, J., and Wang, M. (2024). A 5′ UTR language model for decoding untranslated regions of mRNA and function predictions. Nat. Mach. Intell. 6, 449–460. https:// doi.org/10.1038/s42256-024-00823-9.

157. Peni c, R.J., Vlasi c, T., Huber, R.G., Wan, Y., and Siki c, M. (2025). RiNALMo: general-purpose RNA language models can generalize well on structure prediction tasks. Nat. Commun. 16, 5671. https://doi.org/10. 1038/s41467-025-60872-5.

158. Wang, N., Bian, J., Li, Y., Li, X., Mumtaz, S., Kong, L., and Xiong, H. (2024). Multi-purpose RNA language modelling with motif-aware pretraining and type-guided fine-tuning. Nat. Mach. Intell. 6, 548–557. https://doi.org/10.1038/s42256-024-00836-4.

159. Li, S., Moayedpour, S., Li, R., Bailey, M., Riahi, S., Kogler-Anele, L., Miladi, M., Miner, J., Pertuy, F., Zheng, D., et al. (2024). CodonBERT large language model for mRNA vaccines. Genome Res. 34, 1027–1035. https://doi.org/10.1101/GR.278870.123.

160. Zhang, Z., Jin, R., Chao, L., Xu, G., Zhang, Y., Zhou, G., Yin, D., Guo, Y., Fu, Y., Yang, Y., et al. (2025). RNAGenesis: A Generalist Foundation Model for Functional RNA Therapeutics. Preprint at bioRxiv. https:// doi.org/10.1101/2024.12.30.630826.

161. Shulgina, Y., Trinidad, M.I., Langeberg, C.J., Nisonoff, H., Chithrananda, S., Skopintsev, P., Nissley, A.J., Patel, J., Boger, R.S., Shi, H., et al. (2024). RNA language models predict mutations that improve RNA function. Nat. Commun. 15, 10627. https://doi.org/10.1038/s41467-024- 54812-y.

162. Zhao, Y., Oono, K., Takizawa, H., and Kotera, M. (2024). GenerRNA: A generative pre-trained language model for de novo RNA design. PLoS One 19, e0310814. https://doi.org/10.1371/JOURNAL.PONE.0310814.

163. Patel, S., Peng, F.Z., Fraser, K., Friedman, A.D., Chatterjee, P., and Yao, S. (2025). EvoFlow-RNA: Generating and Representing non-coding RNA with a Language Model. Preprint at bioRxiv. https://doi.org/10.1101/ 2025.02.25.639942.

164. Zhang, H., Liu, H., Xu, Y., Huang, H., Liu, Y., Wang, J., Qin, Y., Wang, H., Ma, L., Xun, Z., et al. (2025). Deep generative models design mRNA sequences with enhanced translational capacity and stability. Science 390, eadr8470. https://doi.org/10.1126/SCIENCE.ADR8470.

165. Wittkopp, P.J., and Kalay, G. (2011). Cis-regulatory elements: Molecular mechanisms and evolutionary processes underlying divergence. Nat. Rev. Genet. 13, 59–69. https://doi.org/10.1038/nrg3095.

166. Leinonen, R., Sugawara, H., and Shumway, M.; International Nucleotide Sequence Database Collaboration (2011). The Sequence Read Archive. Nucleic Acids Res. 39, D19–D21. https://doi.org/10.1093/NAR/ GKQ1019.

167. Benson, D.A., Cavanaugh, M., Clark, K., Karsch-Mizrachi, I., Lipman, D.J., Ostell, J., and Sayers, E.W. (2013). GenBank. Nucleic Acids Res. 41, D36–D42. https://doi.org/10.1093/NAR/GKS1195.

168. ENCODE Project Consortium (2012). An integrated encyclopedia of DNA elements in the human genome. Nature 489, 57–74. https://doi.org/10. 1038/nature11247.

169. ENCODE Project Consortium, Moore, J.E., Purcaro, M.J., Pratt, H.E., Epstein, C.B., Shoresh, N., Adrian, J., Kawli, T., Davis, C.A., Dobin, A., et al. (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. Nature 583, 699–710. https://doi.org/10.1038/ s41586-020-2493-4.

170. Roadmap Epigenomics Consortium, Kundaje, A., Meuleman, W., Ernst, J., Bilenky, M., Yen, A., Heravi-Moussavi, A., Kheradpour, P., Zhang, Z., Wang, J., et al. (2015). Integrative analysis of 111 reference human epigenomes. Nature 518, 317–330. https://doi.org/10.1038/nature14248.


<!-- page 16 | read_via: text-layer -->

171. Preissl, S., Gaulton, K.J., and Ren, B. (2023). Characterizing cis-regulatory elements using single-cell epigenomics. Nat. Rev. Genet. 24, 21–43. https://doi.org/10.1038/s41576-022-00509-1.

172. Gaulton, K.J., Preissl, S., and Ren, B. (2023). Interpreting non-coding disease-associated human variants using single-cell epigenomics. Nat. Rev. Genet. 24, 516–534. https://doi.org/10.1038/s41576-023-00598-6.

173. Stuart, T., and Satija, R. (2019). Integrative single-cell analysis. Nat. Rev. Genet. 20, 257–272. https://doi.org/10.1038/s41576-019-0093-7.

174. Pfeifer, G.P., and Jin, S.G. (2024). Methods and applications of genome-wide profiling of DNA damage and rare mutations. Nat. Rev. Genet. 25, 846–863. https://doi.org/10.1038/s41576-024-00748-4.

175. Arnold, C.D., Gerlach, D., Stelzer, C., Bory n, Ł.M., Rath, M., and Stark, A. (2013). Genome-Wide Quantitative Enhancer Activity Maps Identified by STARR-seq. Science 339, 1074–1077. https://doi.org/10.1126/SCIENCE.1232542.

176. Kinney, J.B., and McCandlish, D.M. (2019). Massively Parallel Assays and Quantitative Sequence-Function Relationships. Annu. Rev. Genomics Hum. Genet. 20, 99–127. https://doi.org/10.1146/annurev-genom-083118-014845.

177. Bock, C., Datlinger, P., Chardon, F., Coelho, M.A., Dong, M.B., Lawson, K.A., Lu, T., Maroc, L., Norman, T.M., Song, B., et al. (2022). High-content CRISPR screening. Nat. Rev. Methods Primers 2, 9. https://doi.org/10. 1038/s43586-022-00098-7.

178. Zheng, A., Lamkin, M., Zhao, H., Wu, C., Su, H., and Gymrek, M. (2021). Deep neural networks identify sequence context features predictive of transcription factor binding. Nat. Mach. Intell. 3, 172–180. https://doi. org/10.1038/s42256-020-00282-y.

179. Koo, P.K., Majdandzic, A., Ploenzke, M., Anand, P., and Paul, S.B. (2021). Global importance analysis: An interpretability method to quantify importance of genomic features in deep neural networks. PLoS Comput. Biol. 17, e1008925. https://doi.org/10.1371/JOURNAL.PCBI.1008925.

180. Greenside, P., Shimko, T., Fordyce, P., and Kundaje, A. (2018). Discovering epistatic feature interactions from neural network models of regulatory DNA sequences. Bioinformatics 34, i629–i637. https://doi.org/10. 1093/BIOINFORMATICS/BTY575.

181. Kim, D.S., Risca, V.I., Reynolds, D.L., Chappell, J., Rubin, A.J., Jung, N., Donohue, L.K.H., Lopez-Pajares, V., Kathiria, A., Shi, M., et al. (2021). The dynamic, combinatorial cis-regulatory lexicon of epidermal differentiation. Nat. Genet. 53, 1564–1576. https://doi.org/10.1038/s41588-021- 00947-3.

182. Kelley, D.R., Snoek, J., and Rinn, J.L. (2016). Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. Genome Res. 26, 990–999. https://doi.org/10.1101/GR. 200535.115.

183. Novakovsky, G., Dexter, N., Libbrecht, M.W., Wasserman, W.W., and Mostafavi, S. (2023). Obtaining genetics insights from deep learning via explainable artificial intelligence. Nat. Rev. Genet. 24, 125–137. https:// doi.org/10.1038/s41576-022-00532-2.

184. Talukder, A., Barham, C., Li, X., and Hu, H. (2021). Interpretation of deep learning in genomics and epigenomics. Brief. Bioinform. 22, bbaa177. https://doi.org/10.1093/BIB/BBAA177.

185. Avsec, Z., Agarwal, V., Visentin, D., Ledsam, J.R., Grabska-Barwinska, A., Taylor, K.R., Assael, Y., Jumper, J., Kohli, P., and Kelley, D.R. (2021). Effective gene expression prediction from sequence by integrating long-range interactions. Nat. Methods 18, 1196–1203. https:// doi.org/10.1038/s41592-021-01252-x.

186. Pampari, A., Shcherbina, A., Kvon, E.Z., Kosicki, M., Nair, S., Kundu, S., Kathiria, A.S., Risca, V.I., Kuningas, K., Alasoo, K., et al. (2025). ChromBPNet: bias factorized, base-resolution deep learning models of chromatin accessibility reveal cis-regulatory sequence syntax, transcription factor footprints and regulatory variants. Preprint at bioRxiv. https:// doi.org/10.1101/2024.12.25.630221.

187. de Boer, C.G., and Taipale, J. (2024). Hold out the genome: a roadmap to solving the cis-regulatory code. Nature 625, 41–50. https://doi.org/10. 1038/s41586-023-06661-w.

188. Wang, Y., Wang, H., Wei, L., Li, S., Liu, L., and Wang, X. (2020). Synthetic promoter design in Escherichia coli based on a deep generative network. Nucleic Acids Res. 48, 6403–6412. https://doi.org/10.1093/NAR/ GKAA325.

189. Linder, J., Bogard, N., Rosenberg, A.B., and Seelig, G. (2020). A Generative Neural Network for Maximizing Fitness and Diversity of Synthetic DNA and Protein Sequences. Cell Syst. 11, 49–62.e16. https://doi.org/ 10.1016/J.CELS.2020.05.007.

190. Zrimec, J., Fu, X., Muhammad, A.S., Skrekas, C., Jauniskis, V., Speicher, N.K., Bo¨ rlin, C.S., Verendel, V., Chehreghani, M.H., Dubhashi, D., et al. (2022). Controlling gene expression with deep generative design of regulatory DNA. Nat. Commun. 13, 5099. https://doi.org/10.1038/s41467- 022-32818-8.

191. Zhang, P., Wang, H., Xu, H., Wei, L., Liu, L., Hu, Z., and Wang, X. (2023). Deep flanking sequence engineering for efficient promoter design using DeepSEED. Nat. Commun. 14, 6309. https://doi.org/10.1038/S41467- 023-41899-Y.

192. Wang, X., Xu, K., Tan, Y., Yu, S., Zhao, X., and Zhou, J. (2023). Deep Learning-Assisted Design of Novel Promoters in Escherichia coli. Adv. Genet. 4, 2300184. https://doi.org/10.1002/GGN2.202300184.

193. Du, Q., Poon, M.N., Zeng, X., Zhang, P., Wei, Z., Wang, H., Wang, Y., Wei, L., and Wang, X. (2024). Synthetic promoter design in Escherichia coli based on multinomial diffusion model. iScience 27, 111207. https://doi. org/10.1016/j.isci.2024.111207.

194. Hoogeboom, E., Nielsen, D., Jaini, P., Forre´, P., and Welling, M. (2021). Argmax Flows and Multinomial Diffusion: Learning Categorical Distributions. Advances in Neural Information Processing Systems (NeurIPS 2021) 34, 12454–12465.

195. Avdeyev, P., Shi, C., Tan, Y., Dudnyk, K., and Zhou, J. (2023). Dirichlet Diffusion Score Model for Biological Sequence Generation. Proceedings of the 40th International Conference on Machine Learning (ICMR 2023) PMLR 202, 1276–1301.

196. Li, Z., Ni, Y., Beardall, W.A.V., Xia, G., Das, A., August, T., Huygelen, B., Stan, G.-B., and Zhao, Y. (2024). DiscDiff: Latent Diffusion Model for DNA Sequence Generation. Preprint at arXiv. https://doi.org/10.48550/arXiv. 2402.06079.

197. DaSilva, L.F., Senan, S., Patel, Z.M., Janardhan Reddy, A., Gabbita, S., Nussbaum, Z., Valdez Co´ rdova, C.M., Wenteler, A., Weber, N., Tunjic, T.M., et al. (2024). DNA-Diffusion: Leveraging Generative Models for Controlling Chromatin Accessibility and Gene Expression via Synthetic Regulatory Elements. Preprint at bioRxiv. https://doi.org/10.1101/2024. 02.01.578352.

198. Stark, H., Jing, B., Wang, C., Corso, G., Berger, B., Barzilay, R., and Jaakkola, T. (2024). Dirichlet Flow Matching with Applications to DNA Sequence Design. Proceedings of the 41st International Conference on Machine Learning (ICML) PMLR 235, 46495–46513.

199. Tang, S., Zhang, Y., Tong, A., and Chatterjee, P. (2025). Gumbel-Softmax Flow Matching with Straight-Through Guidance for Controllable Biological Sequence Generation. Preprint at arXiv. https://doi.org/10.48550/arXiv.2503.17361.

200. Davis, O., Kessler, S., Petrache, M., Ceylan, _I. _I., Bronstein, M., and Bose, A.J. (2024). Fisher Flow Matching for Generative Modeling over Discrete Data. Advances in Neural Information Processing Systems (NeurIPS 2024) 37, 139054–139084.

201. Kotopka, B.J., and Smolke, C.D. (2020). Model-driven generation of artificial yeast promoters. Nat. Commun. 11, 2113. https://doi.org/10.1038/ s41467-020-15977-4.

202. Vaishnav, E.D., de Boer, C.G., Molinet, J., Yassour, M., Fan, L., Adiconis, X., Thompson, D.A., Levin, J.Z., Cubillos, F.A., and Regev, A. (2022). The evolution, evolvability and engineering of gene regulatory DNA. Nature 603, 455–463. https://doi.org/10.1038/s41586-022-04506-6.

203. de Almeida, B.P., Reiter, F., Pagani, M., and Stark, A. (2022). DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. Nat. Genet. 54, 613–624. https://doi.org/10.1038/s41588-022-01048-5.


<!-- page 17 | read_via: text-layer -->

204. de Almeida, B.P., Schaub, C., Pagani, M., Secchia, S., Furlong, E.E.M., and Stark, A. (2024). Targeted design of synthetic enhancers for selected tissues in the Drosophila embryo. Nature 626, 207–211. https://doi.org/ 10.1038/s41586-023-06905-9.

205. Taskiran, I.I., Spanier, K.I., Dickma¨ nken, H., Kempynck, N., Pancı´kova´, A., Eks ‚i, E.C., Hulselmans, G., Ismail, J.N., Theunis, K., Vandepoel, R., et al. (2024). Cell-type-directed design of synthetic enhancers. Nature 626, 212–220. https://doi.org/10.1038/s41586-023-06936-2.

206. Gosai, S.J., Castro, R.I., Fuentes, N., Butts, J.C., Mouri, K., Alasoadura, M., Kales, S., Nguyen, T.T.L., Noche, R.R., Rao, A.S., et al. (2024). Machine-guided design of cell-type-targeting cis-regulatory elements. Nature 634, 1211–1220. https://doi.org/10.1038/s41586-024-08070-z.

207. Sinai, S., Wang, R., Whatley, A., Slocum, S., Locane, E., and Kelsic, E.D. (2020). AdaLead: A simple and robust adaptive greedy search algorithm for sequence design. Preprint at arXiv. https://doi.org/10.48550/arXiv. 2010.02141.

208. Kirkpatrick, S., Gelatt, C.D., and Vecchi, M.P. (1983). Optimization by Simulated Annealing. Science 220, 671–680. https://doi.org/10.1126/ SCIENCE.220.4598.671.

209. Linder, J., and Seelig, G. (2021). Fast activation maximization for molecular sequence design. BMC Bioinform. 22, 510. https://doi.org/10.1186/ s12859-021-04437-5.

210. Gu, Y., Su, J., Xia, J., Wu, P., Wu, H., Su, Y., Wei, P.J., and Zheng, C.H. (2025). De novo promoter design method based on deep generative and dynamic evolution algorithm. Nucleic Acids Res. 53, gkaf833. https://doi. org/10.1093/NAR/GKAF833.

211. Lal, A., Garfield, D., Biancalani, T., and Eraslan, G. (2024). Designing realistic regulatory DNA with autoregressive language models. Genome Res. 34, 1411–1420. https://doi.org/10.1101/GR.279142.124.

212. Remmel, A. (2024). Twenty years of Addgene. Nature 634, 254–256. https://doi.org/10.1038/D41586-024-03152-4.

213. McLaughlin, J.A., Myers, C.J., Zundel, Z., Mısırlı, G., Zhang, M., Ofiteru, I.D., Gon˜ i-Moreno, A., and Wipat, A. (2018). SynBioHub: A Standards-Enabled Design Repository for Synthetic Biology. ACS Synth. Biol. 7, 682–688. https://doi.org/10.1021/acssynbio.7b00403.

214. Ham, T.S., Dmytriv, Z., Plahar, H., Chen, J., Hillson, N.J., and Keasling, J.D. (2012). Design, implementation and practice of JBEI-ICE: an open source biological part registry platform and tools. Nucleic Acids Res. 40, e141. https://doi.org/10.1093/NAR/GKS531.

215. Martı´nez-Garcı´a, E., Fraile, S., Algar, E., Aparicio, T., Vela´ zquez, E., Calles, B., Tas, H., Bla´ zquez, B., Martı´n, B., Prieto, C., et al. (2023). SEVA 4.0: an update of the Standard European Vector Architecture database for advanced analysis and programming of bacterial phenotypes. Nucleic Acids Res. 51, D1558–D1567. https://doi.org/10.1093/NAR/ GKAC1059.

216. Czar, M.J., Cai, Y., and Peccoud, J. (2009). Writing DNA with GenoCADTM. Nucleic Acids Res. 37, W40–W47. https://doi.org/10.1093/ NAR/GKP361.

217. Myers, C.J., Barker, N., Jones, K., Kuwahara, H., Madsen, C., and Nguyen, N.P.D. (2009). iBioSim: a tool for the analysis and design of genetic circuits. Bioinformatics 25, 2848–2849. https://doi.org/10.1093/ BIOINFORMATICS/BTP457.

218. Watanabe, L., Nguyen, T., Zhang, M., Zundel, Z., Zhang, Z., Madsen, C., Roehner, N., and Myers, C. (2019). IBIOSIM 3: A Tool for Model-Based Genetic Circuit Design. ACS Synth. Biol. 8, 1560–1563. https://doi.org/ 10.1021/acssynbio.8b00078.

219. Nielsen, A.A.K., Der, B.S., Shin, J., Vaidyanathan, P., Paralanov, V., Strychalski, E.A., Ross, D., Densmore, D., and Voigt, C.A. (2016). Genetic circuit design automation. Science 352, aac7341. https://doi.org/10.1126/ science.aac7341.

220. Jones, T.S., Oliveira, S.M.D., Myers, C.J., Voigt, C.A., and Densmore, D. (2022). Genetic circuit design automation with Cello 2.0. Nat. Protoc. 17, 1097–1113. https://doi.org/10.1038/s41596-021-00675-2.

221. Groher, A.C., Jager, S., Schneider, C., Groher, F., Hamacher, K., and Suess, B. (2019). Tuning the Performance of Synthetic Riboswitches using Machine Learning. ACS Synth. Biol. 8, 34–44. https://doi.org/10.1021/ acssynbio.8b00207.

222. Valeri, J.A., Collins, K.M., Ramesh, P., Alcantar, M.A., Lepe, B.A., Lu, T.K., and Camacho, D.M. (2020). Sequence-to-function deep learning frameworks for engineered riboregulators. Nat. Commun. 11, 5058. https://doi.org/10.1038/s41467-020-18676-2.

223. Angenent-Mari, N.M., Garruss, A.S., Soenksen, L.R., Church, G., and Collins, J.J. (2020). A deep learning approach to programmable RNA switches. Nat. Commun. 11, 5057. https://doi.org/10.1038/s41467- 020-18677-1.

224. An, L., Said, M., Tran, L., Majumder, S., Goreshnik, I., Lee, G.R., Juergens, D., Dauparas, J., Anishchenko, I., Coventry, B., et al. (2024). Binding and sensing diverse small molecules using shape-complementary pseudocycles. Science 385, 276–282. https://doi.org/10.1126/science. adn3780.

225. Praetorius, F., Leung, P.J.Y., Tessmer, M.H., Broerman, A., Demakis, C., Dishman, A.F., Pillai, A., Idris, A., Juergens, D., Dauparas, J., et al. (2023). Design of stimulus-responsive two-state hinge proteins. Science 381, 754–760. https://doi.org/10.1126/science.adg7731.

226. Wessels, H.H., Stirn, A., Me´ ndez-Mancilla, A., Kim, E.J., Hart, S.K., Knowles, D.A., and Sanjana, N.E. (2023). Prediction of on-target and off-target activity of CRISPR–Cas13d guide RNAs using deep learning. Nat. Biotechnol. 42, 628–637. https://doi.org/10.1038/s41587-023- 01830-8.

227. Chuai, G., Ma, H., Yan, J., Chen, M., Hong, N., Xue, D., Zhou, C., Zhu, C., Chen, K., Duan, B., et al. (2018). DeepCRISPR: Optimized CRISPR guide RNA design by deep learning. Genome Biol. 19, 80. https://doi.org/10. 1186/s13059-018-1459-4.

228. Ruffolo, J.A., Nayfach, S., Gallagher, J., Bhatnagar, A., Beazer, J., Hussain, R., Russ, J., Yip, J., Hill, E., Pacesa, M., et al. (2025). Design of highly functional genome editors by modelling CRISPR–Cas sequences. Nature 645, 518–525. https://doi.org/10.1038/s41586-025-09298-z.

229. Xie, M., and Fussenegger, M. (2018). Designing cell function: assembly of synthetic gene circuits for cell biology applications. Nat. Rev. Mol. Cell Biol. 19, 507–525. https://doi.org/10.1038/s41580-018-0024-z.

230. English, M.A., Gayet, R.V., and Collins, J.J. (2021). Designing Biological Circuits: Synthetic Biology within the Operon Model and beyond. Annu. Rev. Biochem. 90, 221–244. https://doi.org/10.1146/annurev-biochem- 013118-111914.

231. Gao, Y., Wang, L., and Wang, B. (2023). Customizing cellular signal processing by synthetic multi-level regulatory circuits. Nat. Commun. 14, 8415. https://doi.org/10.1038/s41467-023-44256-1.

232. Di Blasi, R., Pisani, M., Tedeschi, F., Marbiah, M.M., Polizzi, K., Furini, S., Siciliano, V., and Ceroni, F. (2023). Resource-aware construct design in mammalian cells. Nat. Commun. 14, 3576. https://doi.org/10.1038/ s41467-023-39252-4.

233. Alcantar, M.A., English, M.A., Valeri, J.A., and Collins, J.J. (2024). A high-throughput synthetic biology approach for studying combinatorial chromatin-based transcriptional regulation. Mol. Cell 84, 2382–2396.e9. https://doi.org/10.1016/j.molcel.2024.05.025.

234. Rai, K., O’Connell, R.W., Piepergerdes, T.C., Wang, Y., Brown, L.B.C., Samra, K.D., Wilson, J.A., Lin, S., Zhang, T.H., Ramos, E.M., et al. (2026). Ultra-high throughput mapping of genetic design space. Nature. https://doi.org/10.1038/s41586-025-09933-9.

235. Shen, J., Liu, F., Tu, Y., and Tang, C. (2021). Finding gene network topologies for given biological function with recurrent neural network. Nat. Commun. 12, 3125. https://doi.org/10.1038/s41467-021-23420-5.

236. Federhen, S. (2012). The NCBI Taxonomy database. Nucleic Acids Res. 40, D136–D143. https://doi.org/10.1093/NAR/GKR1178.

237. Harrow, J., Frankish, A., Gonzalez, J.M., Tapanari, E., Diekhans, M., Kokocinski, F., Aken, B.L., Barrell, D., Zadissa, A., Searle, S., et al. (2012). GENCODE: The reference human genome annotation for The ENCODE Project. Genome Res. 22, 1760–1774. https://doi.org/10.1101/GR. 135350.111.

238. Parks, D.H., Chuvochina, M., Rinke, C., Mussig, A.J., Chaumeil, P.A., and Hugenholtz, P. (2022). GTDB: an ongoing census of bacterial and <!-- page 18 continues this paragraph | read_via: text-layer --> archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. Nucleic Acids Res. 50, D785– D794. https://doi.org/10.1093/NAR/GKAB776.


<!-- page 18 | read_via: text-layer -->

239. Camargo, A.P., Call, L., Roux, S., Nayfach, S., Huntemann, M., Palaniappan, K., Ratner, A., Chu, K., Mukherjeep, S., Reddy, T.B.K., et al. (2024). IMG/PR: a database of plasmids from genomes and metagenomes with rich annotations and metadata. Nucleic Acids Res. 52, D164–D173. https://doi.org/10.1093/NAR/GKAD964.

240. Camargo, A.P., Nayfach, S., Chen, I.A., Palaniappan, K., Ratner, A., Chu, K., Ritter, S.J., Reddy, T.B.K., Mukherjee, S., Schulz, F., et al. (2023). IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata. Nucleic Acids Res. 51, D733–D743. https://doi.org/10.1093/NAR/ GKAC1037.

241. Ji, Y., Zhou, Z., Liu, H., and Davuluri, R.V. (2021). DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome. Bioinformatics 37, 2112–2120. https://doi. org/10.1093/BIOINFORMATICS/BTAB083.

242. Zhou, Z., Ji, Y., Li, W., Dutta, P., Davuluri, R.V., and Liu, H. (2024). DNABERT-2: Efficient Foundation Model and Benchmark For Multi-Species Genome. In Proceedings of the 12th International Conference on Learning Representations (ICLR 2024).

243. Zhou, Z., Wu, W., Ho, H., Wang, J., Shi, L., Davuluri, R.V., Wang, Z., and Liu, H. (2025). DNABERT-S: pioneering species differentiation with species-aware DNA embeddings. Bioinformatics 41, i255–i264. https://doi. org/10.1093/BIOINFORMATICS/BTAF188.

244. Dalla-Torre, H., Gonzalez, L., Mendoza-Revilla, J., Lopez Carranza, N., Grzywaczewski, A.H., Oteri, F., Dallago, C., Trop, E., de Almeida, B.P., Sirelkhatim, H., et al. (2025). Nucleotide Transformer: building and evaluating robust foundation models for human genomics. Nat Methods 22, 287–297. https://doi.org/10.1038/S41592-024-02523-Z.

245. Fishman, V., Kuratov, Y., Shmelev, A., Petrov, M., Penzar, D., Shepelin, D., Chekanov, N., Kardymon, O., and Burtsev, M. (2025). GENA-LM: a family of open-source foundational DNA language models for long sequences. Nucleic Acids Res. 53, gkae1310. https://doi.org/10.1093/ NAR/GKAE1310.

246. Cornman, A., West-Roberts, J., Camargo, A.P., Roux, S., Beracochea, M., Mirdita, M., Ovchinnikov, S., and Hwang, Y. (2024). The OMG dataset: An Open MetaGenomic corpus for mixed-modality genomic language modeling. Preprint at bioRxiv. https://doi.org/10.1101/2024.08. 14.607850.

247. Poli, M., Massaroli, S., Nguyen, E., Fu, D.Y., Dao, T., Baccus, S., Bengio, Y., Ermon, S., and Re´, C. (2023). Hyena Hierarchy: Towards Larger Convolutional Language Models. Proceedings of the Mach. Learn. Res 202, 28043–28078. https://proceedings.mlr.press/v202/poli23a/poli23a.pdf.

248. Ku, J., Nguyen, E., Romero, D.W., Brixi, G., Yang, B., Vorontsov, A., Taghibakhshi, A., Lu, A.X., Burke, D.P., Brockman, G., et al. (2025). Systems and Algorithms for Convolutional Multi-hybrid Language Models at Scale. Preprint at arXiv. https://doi.org/10.48550/arXiv.2503.01868.

249. Nguyen, E., Poli, M., Durrant, M.G., Kang, B., Katrekar, D., Li, D.B., Bartie, L.J., Thomas, A.W., King, S.H., Brixi, G., et al. (2024). Sequence modeling and design from molecular to genome scale with Evo. Science 386, eado9336. https://doi.org/10.1126/SCIENCE.ADO9336.

250. Gu, A., and Dao, T. (2024). Mamba: Linear-Time Sequence Modeling with Selective State Spaces. In Proceedings of the 1st Conference on Language Modeling (COLM 2024).

251. Nguyen, E., Poli, M., Faizi, M., Thomas, A., Birch-Sykes, C., Wornow, M., Patel, A., Rabideau, C., Massaroli, S., Bengio, Y., et al. (2023). HyenaDNA: Long-Range Genomic Sequence Modeling at Single Nucleotide Resolution. Advances in Neural Information Processing Systems (NeurIPS 2023) 36, 43177–43201.

252. Schiff, Y., Kao, C.H., Gokaslan, A., Dao, T., Gu, A., and Kuleshov, V. (2024). Caduceus: Bi-Directional Equivariant Long-Range DNA Sequence Modeling. Proceedings of the 41st International Conference on Machine Learning (ICMR 2024) PMLR 235, 43632–43648.

253. Brixi, G., Durrant, M.G., Ku, J., Poli, M., Brockman, G., Chang, D., Gonzalez, G.A., King, S.H., Li, D.B., Merchant, A.T., et al. (2025). Genome modeling and design across all domains of life with Evo 2. Preprint at bioRxiv. https://doi.org/10.1101/2025.02.18.638918.

254. Parks, D.H., Imelfort, M., Skennerton, C.T., Hugenholtz, P., and Tyson, G.W. (2015). CheckM: assessing the quality of microbial genomes recovered from isolates, single cells, and metagenomes. Genome Res. 25, 1043–1055. https://doi.org/10.1101/GR.186072.114.

255. Linder, J., Srivastava, D., Yuan, H., Agarwal, V., and Kelley, D.R. (2025). Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. Nat. Genet. 57, 949–961. https://doi.org/10.1038/ s41588-024-02053-6.

256. King, S.H., Driscoll, C.L., Li, D.B., Guo, D., Merchant, A.T., Brixi, G., Wilkinson, M.E., and Hie, B.L. (2025). Generative design of novel bacteriophages with genome language models. Preprint at bioRxiv. https://doi. org/10.1101/2025.09.12.675911.

257. Li, Y., and Chen, L. (2014). Big Biological Data: Challenges and Opportunities. Genomics Proteomics Bioinformatics 12, 187–189. https://doi. org/10.1016/J.GPB.2014.10.001.

258. Aldulijan, I., Beal, J., Billerbeck, S., Bouffard, J., Chambonnier, G., Ntelkis, N., Guerreiro, I., Holub, M., Ross, P., Selvarajah, V., et al. (2023). Functional Synthetic Biology. Synth. Biol. (Oxf) 8, ysad006. https://doi. org/10.1093/SYNBIO/YSAD006.

259. Miller, C., Portlock, T., Nyaga, D.M., and O’Sullivan, J.M. (2024). A review of model evaluation metrics for machine learning in genetics and genomics. Front. Bioinform. 4, 1457619. https://doi.org/10.3389/fbinf.2024. 1457619.

260. Fatumo, S., Chikowore, T., Choudhury, A., Ayub, M., Martin, A.R., and Kuchenbaecker, K. (2022). A roadmap to increase diversity in genomic studies. Nat. Med. 28, 243–250. https://doi.org/10.1038/s41591-021- 01672-4.

261. Li, Q., Hu, Z., Wang, Y., Li, L., Fan, Y., King, I., Jia, G., Wang, S., Song, L., and Li, Y. (2024). Progress and opportunities of foundation models in bioinformatics. Brief. Bioinform. 25, bbae548. https://doi.org/10.1093/BIB/ BBAE548.

262. Yang, Y., Lin, M., Zhao, H., Peng, Y., Huang, F., and Lu, Z. (2024). A survey of recent methods for addressing AI fairness and bias in biomedicine. J. Biomed. Inform. 154, 104646. https://doi.org/10.1016/J.JBI.2024. 104646.

263. Kaneko, M., Bollegala, D., and Okazaki, N. (2023). The Impact of Debiasing on the Performance of Language Models in Downstream Tasks Is Underestimated. Preprint at arXiv. https://doi.org/10.48550/arXiv. 2309.09092.

264. Mumuni, A., and Mumuni, F. (2022). Data augmentation: A comprehensive survey of modern approaches. Array 16, 100258. https://doi.org/ 10.1016/J.ARRAY.2022.100258.

265. Theodoris, C.V., Xiao, L., Chopra, A., Chaffin, M.D., Al Sayed, Z.R., Hill, M.C., Mantineo, H., Brydon, E.M., Zeng, Z., Liu, X.S., et al. (2023). Transfer learning enables predictions in network biology. Nature 618, 616–624. https://doi.org/10.1038/s41586-023-06139-9.

266. Jose Garau-Luis, J., Bordes, P., Gonzalez, L., Roller, M., de Almeida, B.P., Hexemer, L., Blum, C., Laurent, S., Grzegorzewski, J., Lang, M., et al. (2024). Multi-modal Transfer Learning between Biological Foundation Models. Advances in Neural Information Processing Systems (NeurIPS 2024) 37, 78431–78450.

267. Vincent, F.L., Peter, H., Riashat, I., Marc, G.B., and Joelle, P. (2018). An Introduction to Deep Reinforcement Learning. Found. Trends Mach. Learn. 11, 219–354. https://doi.org/10.1561/2200000071.

268. Zhou, Z., Riley, R., Kautsar, S., Wu, W., Egan, R., Hofmeyr, S., Goldhaber-Gordon, S., Yu, M., Ho, H., Liu, F., et al. (2025). GenomeOcean: An Efficient Genome Foundation Model Trained on Large-Scale Metagenomic Assemblies. Preprint at bioRxiv. https://doi.org/10.1101/2025.01. 30.635558.

269. Karl, F., Pielok, T., Moosbauer, J., Pfisterer, F., Coors, S., Binder, M., Schneider, L., Thomas, J., Richter, J., Lang, M., et al. (2023). Multi-Objective Hyperparameter Optimization in Machine Learning—An Overview. ACM Trans. Evol. Learn. Optim. 3, 1–50. https://doi.org/10.1145/ 3610536.


<!-- page 19 | read_via: text-layer -->

270. Hayes, C.F., Radulescu, R., Bargiacchi, E., Ka¨ llstro¨ m, J., Macfarlane, M., Reymond, M., Verstraeten, T., Zintgraf, L.M., Dazeley, R., Heintz, F., et al. (2022). A Practical Guide to Multi-Objective Reinforcement Learning and Planning. Auton. Agent. Multi-Agent Syst. 36. https://doi.org/10.1007/ s10458-022-09552-y.

271. Melnikov, A., Murugan, A., Zhang, X., Tesileanu, T., Wang, L., Rogov, P., Feizi, S., Gnirke, A., Callan, C.G., Kinney, J.B., et al. (2012). Systematic dissection and optimization of inducible enhancers in human cells using a massively parallel reporter assay. Nat. Biotechnol. 30, 271–277. https:// doi.org/10.1038/nbt.2137.

272. Noderer, W.L., Flockhart, R.J., Bhaduri, A., Diaz de Arce, A.J., Zhang, J., Khavari, P.A., and Wang, C.L. (2014). Quantitative analysis of mammalian translation initiation sites by FACS-seq. Mol. Syst. Biol. 10, 748. https:// doi.org/10.15252/msb.20145136.

273. Radivojevi c, T., Costello, Z., Workman, K., and Garcia Martin, H. (2020). A machine learning Automated Recommendation Tool for synthetic biology. Nat. Commun. 11, 4879. https://doi.org/10.1038/s41467-020- 18008-4.

274. Stephenson, A., Lastra, L., Nguyen, B., Chen, Y.J., Nivala, J., Ceze, L., and Strauss, K. (2023). Physical Laboratory Automation in Synthetic Biology. ACS Synth. Biol. 12, 3156–3169. https://doi.org/10.1021/ACSSYNBIO.3C00345.

275. Carbonell, P., Radivojevic, T., and Garcı´a Martı´n, H. (2019). Opportunities at the Intersection of Synthetic Biology, Machine Learning, and Automation. ACS Synth. Biol. 8, 1474–1477. https://doi.org/10.1021/ACSSYNBIO.8B00540.

276. Pandi, A., Diehl, C., Yazdizadeh Kharrazi, A., Scholz, S.A., Bobkova, E., Faure, L., Nattermann, M., Adam, D., Chapin, N., Foroughijabbari, Y., et al. (2022). A versatile active learning workflow for optimization of genetic and metabolic networks. Nat. Commun. 13, 3876. https://doi.org/ 10.1038/s41467-022-31245-z.

277. Borkowski, O., Koch, M., Zettor, A., Pandi, A., Batista, A.C., Soudier, P., and Faulon, J.L. (2020). Large scale active-learning-guided exploration for in vitro protein production optimization. Nat. Commun. 11, 1872. https://doi.org/10.1038/s41467-020-15798-5.

278. Cotet, T.-S., Krawczuk, I., Stocco, F., Ferruz, N., Gitter, A., Kurumida, Y., de Almeida Machado, L. de A., Paesani, F., Calia, C.N., Challacombe, C.A., et al. (2025). Crowdsourced Protein Design: Lessons From the Adaptyv EGFR Binder Competition. Preprint at bioRxiv. https://doi.org/ 10.1101/2025.04.17.648362.

279. Armer, C., Kane, H., Cortade, D.L., Redestig, H., Estell, D.A., Yusuf, A., Rollins, N., Spinner, A., Marks, D., Brunette, T.J., et al. (2025). Results of the Protein Engineering Tournament: An Open Science Benchmark for Protein Modeling and Design. Proteins 93, 2005–2014. https://doi. org/10.1002/prot.70008.
