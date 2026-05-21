# Sequence-based generative AI design of versatile tryptophan synthases

Received: 22 August 2025

Accepted: 22 December 2025

Published online: 14 January 2026

![](images/e6f1c582b8882579603b3a7bbecfb2d7ed038cd0812f6f523e62232f7baac89f.jpg)

Check for updates

Théophile Lambert $^{1,5}$ , Amin Tavakoli $^{2}$ , Gautham Dharuman $^{3}$ , Jason Yang $^{1}$ , Vignesh Bhethanabotla $^{1}$ , Sukhvinder Kaur $^{4}$ , Matthew Hill $^{4}$ , Arvind Ramanathan $^{3}$ , Anima Anandkumar $^{2}$ & Frances H. Arnold $^{1}$

Enzymes are powerful and sustainable catalysts, but their widespread application is limited by the difficulty of identifying functional starting points for optimization, creating a major bottleneck in early-stage biocatalyst discovery. Designing libraries of such starting enzymes remains particularly challenging. Here, we use the GenSLM protein language model to generate novel $\beta$ -subunit of tryptophan synthase (TrpB) enzymes that express in Escherichia coli and are both stable and catalytically active. Many generated TrpBs also display significant substrate promiscuity, outperforming their natural counterparts on non-native substrates. Some even surpass laboratory-evolved TrpBs. Comparison of the most-active and most-promiscuous generated TrpB to its closest natural homolog confirms that the enhanced versatility is absent from the natural enzyme, highlighting the creative potential of generative models. These results demonstrate that the generated TrpBs not only preserve natural structure and function but also acquire non-natural properties, establishing generative models as powerful tools for biocatalyst discovery and engineering.

Enzymes are exceptionally powerful, selective, and versatile catalysts for efficient and sustainable production of chemicals, fuels, materials, and pharmaceuticals, offering attractive alternatives to traditional chemical methods $^{1-4}$ . However, to meet the performance requirements of industrial applications, enzymes often require tailored optimization. In this context, directed evolution (DE) has emerged as a robust and broadly applicable strategy, using iterative rounds of mutagenesis and screening to progressively improve an enzyme toward a desired function $^{5}$ . Its success in producing industrially viable biocatalysts has been well documented, and recent advances in AI-guided design and laboratory automation can further streamline the DE workflow, significantly accelerating the pace and efficiency of enzyme engineering $^{6-9}$ .

Despite its broad applicability, directed evolution (DE) remains fundamentally limited by the need for a starting enzyme with measurable activity toward the target function. Identifying an enzyme with such initial activity is still largely empirical, with no universal strategy currently available. One common approach is to repurpose an existing enzyme by exploiting its ability to catalyze reactions or accept substrates beyond its native biological context, a property known as catalytic or substrate promiscuity $^{10}$ . This typically begins by hypothesizing enzyme families that could accommodate the desired transformation based on mechanistic or substrate similarities. Libraries of enzymes are then constructed either by sampling natural sequence diversity or by creating mutant libraries from a small subset of representative enzymes. Both sampling natural sequences and mutating a given enzyme present challenges: natural enzymes may express poorly or have narrow specificity, while mutagenesis covers only a restricted sequence space and frequently yields a high proportion of inactive variants. The process is labor-intensive and time-consuming, with outcomes largely dictated by chance and the composition of the available enzyme libraries. Although DE has helped

$^{1}$ Division of Chemistry and Chemical Engineering, California Institute of Technology, Pasadena, CA, USA. $^{2}$ Department of Computing and Mathematical Sciences, California Institute of Technology, Pasadena, CA, USA. $^{3}$ Argonne National Laboratory, Lemont, IL, USA. $^{4}$ Elegen Corp, San Carlos, CA, USA. $^{5}$ Present address: Institut de Chimie Moléculaire et des Matériaux d'Orsay (ICMMO), Université Paris-Saclay, CNRS UMR8182, Orsay, France.

e-mail: anima@caltech.edu; frances@cheme.caltech.edu unlock many useful biocatalysts $^{11,12}$ , many promising transformations remain unexplored, and the uncertainty and duration of this process continue to limit the broader industrial adoption of enzymes as catalysts, particularly when compared to the speed and reliability of conventional synthetic chemistry $^{2,4}$ .

To address the challenge of identifying novel enzymes with desired functions, we propose to use protein language models (PLMs) to generate libraries of enzymes that can be screened for target activities $^{9,13,14}$ . PLM-generated proteins offer significant advantages over natural ones: they can explore regions of sequence space far from known proteins, while also allowing conditioning or filtering to incorporate desirable features $^{15-18}$ . Recent experimental applications have validated this approach: PLMs can generate functional proteins with real-world relevance, marking a turning point for machine learning in protein engineering $^{13,19-22}$ . Building on this promise, we used the GenSLM model, originally developed for genome-scale applications. Unlike most protein language models, which are trained on amino acid sequences, GenSLM learns interactions within DNA sequences at the codon level. However, experimental validation of DNA-sequence-based models has so far been limited and remains an open area for exploration $^{15,22,23}$ .

To assess the model's generative potential, we selected a mechanistically challenging enzyme as a test case. We focused on the $\beta$ -subunit of tryptophan synthase (TrpB), a subunit of the heterotetrameric tryptophan synthase complex (TrpS), a longstanding model in mechanistic enzymology. TrpS consists of two TrpA and two TrpB subunits that together catalyze a multistep biosynthetic transformation involving at least nine distinct chemical steps. TrpA produces indole, which is channeled to TrpB through a 20–25 Å substrate tunnel, where it reacts with L-serine to form L-tryptophan. This latter transformation requires the pyridoxal phosphate (PLP) cofactor and a finely tuned network of catalytic residues. Efficient catalysis depends on large-scale conformational dynamics between and within subunits, which regulate transitions between low-activity (open) and high-activity (closed) states, enabling the control of substrate binding, intermediate stabilization, and product release. The TrpB catalytic cycle is shown in Fig. 1B $^{24}$ .

TrpB is an attractive industrial biocatalyst that provides an efficient and scalable route for synthesizing noncanonical amino acids $^{25}$ . A major breakthrough for its usage was the creation of PfTrpB-0B2, a stand-alone catalyst whose activity is no longer dependent on its natural partner TrpA $^{26}$ . This greatly enhanced its evolvability and opened

A   
![](images/97f1983462c6e0fedf5ca2a49dd281fa8606dad6c1dbed8180c048c22f30a859.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["Protein Sequences from Natural Database"] --> B["Selection of Promising Scaffolds"]
    B --> C["Gene Synthesis and Library Construction"]
    C --> D["Screening for Activity"]
    D --> E["Directed Evolution"]
    E --> F["Enzyme Suitable for Industrial applications"]
```
</details>

![](images/71b528c021a40abdf69df1475bc75e69fd9852a7d70126502ecdba6bc461ce52.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["This Work"] --> B["GenSLM"]
    B --> C["Filtering Pipeline to Improve Discovery"]
    C --> D["Output"]
    style A fill:#f9f,stroke:#333
    style B fill:#ccf,stroke:#333
    style C fill:#cfc,stroke:#333
    style D fill:#fcc,stroke:#333
```
</details>

A slow, resource-intensive, and uncertain process, often limited by poor expression, weak activity, narrow specificity, and minimal coverage of sequence space.

![](images/5cdcf2fef5c67a1821c25863de1b799a13fa911afe43a1af62c36102ed41b962.jpg)  
Rapid fine-tuning and filtering yielding variants with high expression, stability, high activity, and substrate promiscuity.

![](images/967daaf2806bdd905e143141f64b567636d1a5533bedc36ef2c54b48108315d6.jpg)

B   
![](images/e3ed0d9bab5b2e85533cea388873cd73e945302f399addbeef89ded4545fa89b.jpg)

<details>
<summary>chemical</summary>

Catalytic cycle diagram showing enzyme-catalyzed reactions involving L-Trp, L-Ser, and amino acid residues like E(Aex1), E(Aex2), etc.
</details>

C

![](images/4aacdfdc69f7b809337f45c3d4eeb99000d7c21e383ecb0fd244c675e277f691.jpg)

<details>
<summary>chemical</summary>

Chemical reaction scheme showing synthesis of a heterocyclic compound using PfTrpB-0B2 catalyst and 7 wt% yield
</details>

Enlicitide Decanoate (MK-0616)   
Phase 3 clinical drug for the treatment of atherosclerotic cardiovascular disease

Fig. 1 | GenSLM-TrpBs: a workflow from in silico design to industrially relevant catalysts. A Conventional strategies for identifying starting points for directed evolution (DE) typically rely on the intrinsic promiscuity of natural enzymes and require substantial time and experimental efforts. In contrast, libraries generated by GenSLM exhibit favorable properties, including high expression, stability, and

catalytic activity, as well as broadened substrate promiscuity, offering an efficient alternative for rapid biocatalyst discovery. B Catalytic cycle of TrpB (residue numbering based on PfTrpB). C An example of industrial application of engineered TrpBs in the total synthesis of enlicitide decanoate $^{39}$ . Created in BioRender, https://BioRender.com/g3hjmd8.

the door to directed evolution efforts aimed at expanding its catalytic scope. Subsequent engineering campaigns have successfully broadened the substrate range of TrpB to include indole derivatives, indole isosteres, non-indolic aromatic compounds, aliphatic substrates, and L-serine derivatives $^{27-30}$ . In parallel, in vivo evolution using the OrthoRep system yielded active TrpB orthologs with a variety of distinct promiscuity profiles $^{31}$ . Engineered TrpBs have also been coupled with other enzymes to enable the biosynthesis of valuable molecules $^{32}$ . Computational approaches, such as enhanced-sampling molecular dynamics and shortest path map analysis, have helped rationalize these experimental findings by identifying key residues and conformational ensembles associated with stand-alone activity $^{33-35}$ . Ancestral Sequence Reconstruction (ASR) has also been leveraged to investigate the evolutionary trajectory and allosteric regulation of TrpA-TrpB complexes $^{36,37}$ . These studies revealed that ancestral TrpBs were inherently stand-alone enzymes, a property that has since been exploited to engineer solvent-resistant TrpBs $^{38}$ . These engineered TrpBs are now used at industrial scale: AralezBio (San Leandro, CA USA) manufactures tryptophan analogs using evolved TrpBs, and Merck & Co. (Rahway, NJ USA) employs PfTrpB-OB2 in the synthesis of 5-fluorotryptophan, a key building block in the production of enlicitide decanoate, a phase 3 clinical candidate (Fig. 1C) $^{39}$ .

In this work, we show that GenSLM can generate TrpB homologs that are stable, expressible in E. coli, catalytically active, and substrate-promiscuous, outperforming natural TrpBs and, in several cases, even engineered variants. These findings demonstrate that PLM-generated homologs can diverge from the natural sequences in the training data by acquiring beneficial properties such as high promiscuity and activity. Generative models provide a powerful alternative to activity-based screening of natural enzyme for discovery of new activities and have the potential to substantially accelerate biocatalyst discovery and development.

# Results

# Generation of TrpBs using GenSLM

The generative AI framework used here is built on the Genome-Scale Language Model (GenSLM), a large-scale transformer architecture designed to capture biological sequence patterns at the codon level. Unlike most PLMs that operate on amino acid tokens, GenSLM represents sequences as contiguous triplets of nucleotides (64 codons), directly mirroring the translation process from DNA to protein. This codon-level representation not only aligns with the central tenet of molecular biology but also enables the model to incorporate synonymous substitutions while learning protein-level effects. GenSLM was trained at multiple parameter scales, 25 million (25M), 250 million (250M), 2.5 billion (2.5B), and 25 billion (25B), using a dataset of approximately 110 million prokaryotic gene sequences from the Bacterial and Viral Bioinformatics Resource Center (BV-BRC) $^{40}$ . One application of this model was to study the evolutionary dynamics of SARS-CoV-2, where fine-tuning on 1.5 million viral genomes allowed it to predict variant fitness, anticipate emerging lineages, and identify functionally relevant mutations $^{23}$ .

To generate TrpB sequences, we employed the 25M parameter GenSLM and fine-tuned it on a curated dataset of trpB DNA sequences obtained from BV-BRC $^{40}$ containing 30,000 unique trpB nucleotide sequences corresponding to 22,800 unique amino acid sequences after translation. Fine-tuning followed the same procedure developed for SARS-CoV-2, using a contrastive learning objective similar to the masked language modeling strategy implemented in SpanBERT with parameters given in the Methods $^{41}$ .

Building on established sequence- and structure-based criteria $^{42}$ , the generated proteins were subjected to a minimal set of filters designed to remove unpromising sequences. Although more physics informed filters (including docking and thermostability filtering) were initially explored, they were ultimately not employed to avoid introducing biases that might not correlate with experimental outcomes. Instead, the filtering pipeline focused on evaluating structural and sequence integrity, and promoting diversity and novelty across sequence space, thereby enriching the pool of candidates for subsequent experimental validation. We assembled a reference database of >57,000 natural TrpB sequences, including the 22,800 sequences used for fine-tuning and additional UniProt entries retrieved by querying the gene name "trpb" and restricting the sequence length to 200–600 amino acids. This dataset provided both a baseline for integrity comparisons and a diversity control for filtering. Generated sequences were first filtered by length for consistency with natural TrpBs, then modeled using ESMFold $^{43}$ ; only structures with a predicted Local Distance Difference Test (pLDDT) score above 0.8 were retained. Each sequence's maximum sequence identity (MaxID) to the reference set was computed and binned as [100–90%], [90–80%], [80–70%], [70–60%], [60–50%], and [50–40%]. To prioritize divergent and potentially novel candidates, sequences with MaxID above 90% were excluded. Conservation of the catalytic lysine, covalently bound to PLP in the resting state and essential for catalysis, was assessed. Prior to final selection, we ensured that candidate sequences originated from distinct BLAST similarity clusters to avoid redundancy and to maximize coverage of diverse regions in sequence space.

From this filtered set, we selected 105 representative sequences distributed as follows: 30 sequences with 80–90% MaxID, 40 with 70–80%, 20 with 60–70%, 10 with 50–60%, and 5 with 40–50%. This distribution was intentionally biased toward higher-identity sequences, which are generally associated with a greater likelihood of activity, while still preserving lower-identity sequences to explore broader sequence diversity. The final set of E. coli optimized DNA sequences, designated GenSLM-TrpBs in this article, was synthesized by Elegen Corp (Menlo Park, CA USA) and all sequences are provided in Supplementary Data 1.

Embeddings from the GenSLM model were used to compare the distribution of generated sequences with that of natural TrpB sequences. The generated sequences broadly spanned the natural sequence space used for fine-tuning, as shown by the t-distributed stochastic neighbor embedding (t-SNE) plot (Fig. 2A). Principal component analysis (PCA) and uniform manifold approximation and projection (UMAP) analyses of the same dataset are also provided (Supplementary Fig. S2). Positional variability was highly similar between natural and generated sequences, and key conserved residues in natural TrpBs were retained in the generated sequences (Fig. 2B, C). Together, these results indicate that the model successfully captures the structural and evolutionary constraints that define the TrpB sequence landscape.

# GenSLM-TrpBs catalyse tryptophan formation with high stability and robust expression

Our first objective was to evaluate whether the GenSLM-TrpBs exhibited activity for tryptophan synthesis. To this end, we expressed the 105 selected GenSLM-TrpBs in Escherichia coli and compared their performance to several well-characterized natural and engineered TrpB enzymes. Specifically, we selected natural TrpBs from diverse organisms available in our laboratory culture collection, which are known for their reliable heterologous expression: Escherichia coli (EcTrpB), Arabidopsis thaliana (AtTrpB), Pyrococcus furiosus (PfTrpB), Thermotoga maritima (TmTrpB), and Streptomyces albus (SaTrpB). PfTrpB-OB2 was included as a laboratory-evolved and stand-alone TrpB $^{26}$ .

Catalytic activities of the GenSLM-TrpBs and controls were evaluated at both room temperature and 75 °C. The elevated temperature condition was chosen to match the optimal temperature of PfTrpB-0B2 and to probe the thermostability of the generated TrpBs. Residual activity from endogenous E. coli TrpS made it difficult to distinguish low-activity GenSLM-TrpBs from non-functional ones at room temperature. Despite this, 11 GenSLM-TrpBs showed activity clearly above background. Nine had 80–90% and two had 70–80% sequence identity to a natural TrpB. At 75 °C, seven GenSLM-TrpBs retained substantial activity, despite thermostability not being an explicit design criterion (five of these had 80–90% and two had 70–80% sequence identity to the closest natural TrpB). The results are shown in Fig. 3A and Supplementary Fig. S3.

A   
![](images/86384315e2cbbbb21d444d31cbcb199920dc0d26f11110e97f4f1f211275aef6.jpg)

<details>
<summary>bubble</summary>

| x | y | color |
|---|---|-------|
| (data not extractable) | (data not extractable) | (data not extractable) |
</details>

Natural TrpBs used for fine-tuning   
Generated TrpBs   
105 Generated TrpBs Tested Experimentally

B   
![](images/85a335bc6cfa74ffd5d0a97395fcb0c836c46028a1833200442b68605190631f.jpg)

<details>
<summary>line</summary>

| Position | Natural TrpBs | 105 Generated TrpBs Tested Experimentally |
| -------- | ------------- | ------------------------------------------ |
| 0        | ~2.5          | ~2.5                                       |
| 50       | ~2.8          | ~2.7                                       |
| 100      | ~1.5          | ~1.6                                       |
| 150      | ~2.2          | ~2.3                                       |
| 200      | ~1.8          | ~1.9                                       |
| 250      | ~2.5          | ~2.6                                       |
| 300      | ~2.0          | ~2.1                                       |
| 350      | ~1.5          | ~1.6                                       |
| 400      | ~2.8          | ~2.7                                       |
</details>

C

![](images/bc55bdd43a144bf46992d7fe50408d62c15c51354fb3d731293b957ab2793f4b.jpg)

<details>
<summary>text_image</summary>

Natural TrpBs
KGHKETGAGGGGLAGEQGGGSNGEGGLEGAEH
105 Generated TrpBs Tested Experimentally
KGHKETGAGGGGLAGEQGGGSNGEGGLEGAEH
</details>

Fig. 2 | Comparison of natural- and GenSLM-TrpBs. A t-SNE projection showing that GenSLM-TrpBs are well distributed across the natural TrpB sequence space used for fine-tuning. B Sequence variability quantified by Shannon entropy and   
C sequence logo of the most conserved residues. Both analyses indicate that GenSLM-TrpBs recapitulate natural sequence patterns.

![](images/b4ed4a5496fe34eb25599f8bc248263e5ed0697d347f92f3112caa603286473d.jpg)

<details>
<summary>scatter</summary>

| Category         | RT (16h) | 75°C (1h) | Negative Control (pUC19, RT) | Negative Control (pUC19, 75°C) | Evolved Control (PfTrpB-0B2, RT) | Evolved Control (PfTrpB-0B2, 75°C) |
| ---------------- | -------- | --------- | ---------------------------- | ------------------------------ | ---------------------------------- | ----------------------------------- |
| 80-90% MaxID     | 80       | 48        | 8                          | 3                              | 8                                  | 8                                   |
| 70-80% MaxID      | 43       | 24        | 8                          | 3                              | 8                                  | 8                                   |
| 60-70% MaxID      | 10       | 3         | 8                          | 3                              | 8                                  | 8                                   |
| 50-60% MaxID      | 8        | 4         | 8                          | 3                              | 8                                  | 8                                   |
| 40-50% MaxID      | 12       | 2         | 8                          | 3                              | 8                                  | 8                                   |
| Natural TrpBs    | 20       | 43        | 8                          | 3                              | 8                                  | 8                                   |
</details>

B   
![](images/174f8fbcd99f979c525fb7c2d8856772ea9d8bd3e133ea50237710ad313b1a88.jpg)

<details>
<summary>scatter</summary>

| Category | Label | Yield of purification (mg/L) |
|---|---|---|
| 80-90% MaxID | 1617 | 2623 |
| 80-90% MaxID | 3994 | 3994 |
| 80-90% MaxID | 2200 | 2200 |
| 80-90% MaxID | 3599 | 3599 |
| 80-90% MaxID | 3547 | 3547 |
| 80-90% MaxID | 2277 | 2277 |
| 80-90% MaxID | 3495 | 3495 |
| 80-90% MaxID | 3197 | 3197 |
| 70-80% MaxID | 230 | 230 |
| 70-80% MaxID | 231 | 231 |
| Natural TrpBs | At | ~25 |
| Natural TrpBs | Pf | ~25 |
| Natural TrpBs | Ta | ~25 |
| Natural TrpBs | Sa | ~50 |
| Natural TrpBs | Tm | ~25 |
| Evolved TrpB | OB2 | ~10 |
| Evolved TrpB | Ec | ~105 |
| Evolved TrpB | Etc | ~110 |
</details>

C   
![](images/09a3ae4c74729743b4dd0cf011aaf009a61bbc8af33f463a0074e04b844cd7aa.jpg)

<details>
<summary>scatter</summary>

| Tm (°C) | 80-90% MaxID | 70-80% MaxID |
| ------- | ------------ | ------------ |
| 40      | 231          |              |
| 50      | 3493         |              |
| 55      | 2200         |              |
| 55      | 3197         |              |
| 55      | 3994         |              |
| 60      | 2623         |              |
| 60      | 3547         |              |
| 65      |              |              |
| 70      |              |              |
| 70      | 1617         |              |
| 75      | 1617         |              |
| 75      | 2277         |              |
| 75      | 3599         |              |
| 75      | 1617         |              |
| 75      | 230          |              |
| 75      | 1617         |              |
</details>

Fig. 3 | Tryptophan production and biophysical properties of GenSLM-TrpBs. A Truncated violin plots showing the yields of tryptophan formation catalyzed by GenSLM-TrpBs after 16 h at room temperature or 1 h at 75 °C, grouped by sequence identity to natural TrpBs and benchmarked against PfTrpB-OB2. Each point represents the mean of a biological duplicate. Source data are provided as a Source Data   
file. B Expression levels of the most active GenSLM-TrpBs, reported as milligrams of isolated purified protein per liter of culture. C Melting temperatures ( $T_{m}$ ) of the highest-performing GenSLM-TrpBs, measured by thermofluor assay. MaxID: maximum sequence identity to natural TrpBs, RT: room temperature.

Remarkably, several GenSLM-TrpBs exhibited levels of activity comparable to or even exceeding that of PfTrpB-OB2, a variant of PfTrpB specifically evolved for stand-alone function at 75 °C $^{26}$ . Given

that wild-type TrpBs require activation by their TrpA subunit, the high activity of the GenSLM-TrpBs, generated without consideration of TrpA, is noteworthy. It suggests that the model can generate sequences with properties typically acquired only through extensive laboratory evolution. Among these, 230 stands out: its total activity surpasses that of PfTrpB-OB2 at both room temperature and 75 °C. This striking result establishes that a GenSLM-designed TrpB can not only rival but even surpass a laboratory-evolved benchmark enzyme, underscoring the potential of this approach.

To better characterize the most promising GenSLM-TrpBs, we purified eleven enzymes that exhibited activity at room temperature (1617, 2200, 2277, 2623, 3197, 3495, 3547, 3599, 3994, 230, and 231), as well as one (1865) that was active at 75°C but inactive at room temperature. Nine of these TrpBs share 80–90% sequence identity to a natural TrpB, while the remaining three share 70–80%. Expression levels were consistently high, with an average purification yield of 84 mg/L of culture, with four enzymes exceeding 100 mg/L and two approaching 200 mg/L (Fig. 3B). We next evaluated the thermal stability of these TrpBs. Many exhibited two melting transitions, the first between 40–50°C, that has been associated with TrpB dimer rearrangements $^{44}$ . Overall, the melting temperatures ( $T_{m}$ ) were diverse: 5/12 of the tested enzymes exhibited $T_{m}$ above 70°C, 6/12 were in the 50–70°C range, and one had a $T_{m}$ around 40°C (Fig. 3C and Supplementary Fig. S5).

Finally, activity assays on purified proteins conducted under varied conditions (Supplementary Fig. S4) corroborated the activity measured in 96-deep-well lysates at room temperature. However, at 75 °C, only TrpBs from thermophilic organisms (TmTrpB, PfTrpB, and PfTrpB-0B2) retained activity, whereas the GenSLM-TrpBs lost activity. This likely reflects the lower intrinsic thermostability of the GenSLM-TrpBs, which becomes apparent after purification, in contrast to the thermophilic wild-type enzymes that maintain stability under these conditions. Purification itself is known to reduce stability through factors such as buffer exposure, removal from the intracellular milieu, and a single freeze-thaw $^{45,46}$ . Additionally, differences in heat transfer between single-vial and plate-based assay formats could further accelerate denaturation. Interestingly, while 230 was among the most active in lysate, its performance decreased following purification. In contrast, 3599, 3994, and 3547 exhibited superior activity in the purified format, achieving near-quantitative conversions under shorter reaction times and reduced catalyst loadings.

# GenSLM-TrpBs display broader substrate promiscuity than their natural counterparts

We hypothesized that TrpB generated via a PLM might exhibit broader substrate promiscuity compared with their counterparts that evolved naturally. This hypothesis stems from the observation that natural enzymes, like TrpB are typically highly specific, having undergone millions of years of evolutionary pressure to suppress promiscuous activities that could disrupt cellular homeostasis $^{10,47}$ . PLM-generated (or other computationally designed) enzymes may be less optimized and inherently more permissive, potentially offering greater substrate flexibility. Enzymes reconstructed through Ancestral Sequence Reconstruction (ASR), for example, have been shown to display a broader substrate range $^{48}$ . While this has often been attributed to the re-creation of a more permissive ancestral state, it remains unclear whether the observed promiscuity arises from genuine ancestral features or from biases introduced by the reconstruction method itself.

To investigate this, all 105 GenSLM-TrpBs were screened for activity on a panel of non-cognate substrates using lysates in a 96-deepwell format. While natural tryptophan synthase (TrpS) enzymes can accept substituted indoles, the activity is typically limited, and their substrate range is narrow. Reported indole substitutions accepted by the native enzymes include halogens and electron-donating substituents such as methyl, amino, methoxy, or hydroxy groups $^{49-52}$ . To challenge the generated TrpBs, we selected seven substrates that are poorly reactive with wild-type TrpBs and therefore have been targeted in prior directed evolution studies. These included 4-NO $_{2}$ -, 5-NO $_{2}$ -, 6-CN-, and 7-CN-indole. Naphthol is a non-indole compound that no natural TrpS has been reported to process $^{30}$ . L-threonine was also tested as an alternative electrophile, as natural TrpS enzymes display strict specificity for L-serine $^{29}$ . Finally, 5-fluoroindole was included due to its relevance in the industrial synthesis of enlicitide decanoate (Fig. 1C), although it is known to be accepted by natural TrpBs $^{39,51}$ .

We compared the generated TrpBs against enzymes that were specifically evolved in the laboratory for different activities: PfTrpB-0B2 $^{26}$ (PfTrpB stand-alone), TmTriple $^{53}$ (TmTrpB stand-alone), Tm9D8\* $^{54}$ (activity on 4-CN-indole at lower temperatures), Pf0A9 and Pf2A6 $^{28}$ (activity on 4-NO $_{2}$ -indole and indole derivatives), Pf2B9 $^{29}$ (activity with L-threonine), and TmTyrS6/Tm9D8\* E105G $^{30}$ (activity for phenol/naphthol to make tyrosine derivatives). Wild-type TrpBs from five species (EcTrpB, AtTrpB, PfTrpB, TmTrpB, and SaTrpB) were included for comparison. Product identity was confirmed by comparison to authentic standards (chromatograms can be found in Supplementary Fig. S6), and reaction yields were estimated at the isosbestic point (277 nm) $^{31}$ . The results are shown in Fig. 4B, with the complete data available in Supplementary Fig. S7.

Strikingly, for every substrate tested, at least one GenSLM-TrpB exhibited measurable activity. In particular, GenSLM-TrpBs with higher sequence identity to natural TrpBs (70–80% and 80–90%) contain enzymes that showed greater promiscuity compared to the natural TrpBs, while the laboratory-evolved TrpBs consistently displayed high promiscuity (Fig. 4C). A few GenSLM-TrpBs were active on the most challenging substrates–4-NO $_{2}$ -indole, naphthol, and threonine—where only 230 consistently produced UV-detectable products. Nevertheless, some additional GenSLM-TrpBs showed detectable activity by mass spectrometry, providing viable starting points for directed evolution. In contrast, a broader range of active enzymes was identified for 5-NO $_{2}$ -indole, 6-CN-indole, and 7-CN-indole, with many outperforming the natural TrpBs. For 5-fluoroindole, a high background activity from endogenous E. coli TrpS was observed. Yet several GenSLM-designed enzymes, such as 230, 1617, and 3599 achieved impressive yields (99%, 97%, and 60% respectively), significantly exceeding the performance of natural TrpBs and almost reaching the quantitative yield of PfTrpB-OB2, which is used industrially for this exact reaction.

Among these, 230 was particularly notable; it exhibits measurable activity across all tested substrates with yields ranging from 5% to 99% (Fig. 4D). This degree of substrate promiscuity is unprecedented among natural TrpBs. At 37°C, 230 matched or exceeded the performance of the laboratory-evolved enzymes in reactions with 4-NO₂-indole, 5-NO₂-indole, L-threonine, and 7-CN-indole. 3599 exhibited detectable activity across the entire substrate panel, though at lower levels than 230. 1617 was active on six of the seven tested substrates. Figure 4D compares the product yields of these two most promiscuous GenSLM-TrpBs with those of the most promiscuous natural TrpB (AtTrpB), the most promiscuous evolved TrpB Pf2B9, and the industrially relevant PfTrpB-OB2.

# GenSLM introduces functional improvements beyond natural sequence diversity

To better understand the origin of the properties observed in the GenSLM-TrpBs, we asked a central question: do these features merely reflect the natural sequence diversity captured by the model, or do the model introduce novel attributes beyond what is found in nature?

We previously demonstrated that GenSLM-generated sequences broadly span the natural TrpB sequence space while preserving key structural and evolutionary constraints. Notably, catalytically active GenSLM-TrpBs are evenly distributed across this space, indicating that the model sampled multiple distinct functional solutions rather than converging on a single sequence cluster (Supplementary Fig. S8). Despite this close identity with natural sequences, GenSLM-TrpBs exhibited enhanced substrate promiscuity relative to all tested natural homologs. As testing the promiscuity of all the 57,000 known natural TrpBs is impractical, we instead focused on a single representative GenSLM-TrpB, 230, which exhibited both high catalytic activity and broad substrate range. To assess the promiscuity of 230 compared to natural TrpBs, we looked at its closest natural homolog, TrpB from Neobacillus drentensis (NdTrpB, NCBI ID: WP\_335697934.1), which shares $80.5\%$ sequence identity (322 of 400 residues) and had not been previously characterized. Structural modeling using AlphaFold3 $^{55}$ predicted identical folds, with a backbone RMSD of 0.36 Å (Fig. 5B). The active site residues are highly conserved with only one conservative substitution (V → I236) differing by a single methyl group. Figure S9 explicitly shows all mutated residues and highlights the COMM domain. All mutations appear to be located in the terminal region or within/near the loop regions. The gene encoding NdTrpB was synthesized, expressed in E. coli, and the enzyme was purified alongside 230 using the same methods. NdTrpB was expressed at a higher level (75 mg/L of culture) than 230 (5 mg/L), but they exhibited comparable thermal stability ( $T_{m} = 76.5^{\circ}C$ for NdTrpB and $T_{m} = 77.5^{\circ}C$ for

A   
![](images/929f3036f4c245b362f4ae0ad227a44ee60130cd94c45a02b7b4f0ef670526d2.jpg)

<details>
<summary>chemical</summary>

Four indole derivatives labeled (1) to (4), showing different chemical structures with functional groups and charge notations.
</details>

![](images/d0e8ad3902943e07c98e59095ee44eb6080dd09e1e6f948c7d55f22df6a02db0.jpg)

<details>
<summary>chemical</summary>

Chemical structure of naphthol with label 'Other nucleophile' and identifier (5)
</details>

![](images/0cec479be4baa69b7293fdd2941dabc8b023fd715b17d1a73b931f1fe2fe4859.jpg)

<details>
<summary>chemical</summary>

Chemical structure of L-threonine (6), an electrocyclic compound with hydroxyl and amine functional groups
</details>

![](images/b0d7ed913abbb321be603ac0197f92529fea05a6f4c62713b6a8b4da0d31c6a2.jpg)

<details>
<summary>chemical</summary>

Chemical structure of 5-F-indole with labeled indole derivative and number (7)
</details>

B   
![](images/00884184aad6183d22d41c48c0d81f6483e51b392ec63f36addd6f4eeb1ac3ba.jpg)  
C

![](images/592fe96cf7eea974106cab7af09555090d4a89741a3aad370103253c8d03eb74.jpg)

<details>
<summary>scatter</summary>

| Category           | Percentage of substrates accepted per TrpB (in %) |
| ------------------ | --------------------------------------------------- |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
|
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Evolved TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 100                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      (Low) | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 100                                                |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | 105                                                 |
| Natural TrpBs      | nan                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90%
MaxID        | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 80-90% MaxID       | 105                                                 |
| 70-80% MaxID       | 105                                                 |
| 70-80% MaxID       | 105                                                 |
| 70-80% MaxID       | 105                                                 |
| 70-80% MaxID       | 105                                                 |
| 70-80% MaxID       | 105                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80% MaxID       | 102                                                 |
| 70-80%
MaxID        | 135                                                 |
| 70-80% MaxID       | 43                                                  |
| 70-80% MaxID       | 43                                                  |
| 70-80% MaxID       | 43                                                  |
| 70-80% MaxID       | 43                                                  |
| 70-80% MaxID       | 43                                                  |
| 70-80% MaxID       | 43                                                  |
| 60-70% MaxID       | 135                                                 |
| 60-70% MaxID       | 43                                                  |
| 60-70% MaxID       | 43                                                  |
| 60-70% MaxID       | 43                                                  |
| 60-70% MaxID       | 43                                                  |
| 60-70% MaxID       | 43                                                  |
| 60-77.5% MaxID     | nan                                                   |
| 65-72.5% MaxID     | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.25% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 67.75% MaxID      | nan                                                   |
|
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxID      | nan                                                   |
| 62.25% MaxIM       | nan                                                   |
| The Low Substrates (Low)   | ~15                                               |
| The Medium Substrates (Medium)   | ~43                                              |
| The High Substrates (High)    | ~43                                              |
| The Low Substrates (Low)    | ~43                                              |
| The Medium Substrates (Medium)   | ~43                                              |
| The High Substrates (Medium)   | ~43                                              |
| The Low Substrates (Low)    | ~43                                              |
| The Medium Substrates (Medium)   | ~43                                              |
| The High Substrates (Medium)   | ~43                                              |
| The Low Substrates (Low)    | ~43                                              |
|
| The Medium Substrates (Medium)   | ~43                                              |
|
| The High Substrates (Medium)   | ~43                                              |
|
| The Low Substrates (Low)    | ~43                                              |
|
|
| The Medium Substrates (Medium)   | ~43                                              |
|
| The High Substrates (Medium)   | ~43                                              |
|
| The Low Substrates (Low)    | ~43                                              |
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|                          |
</details>

D   
![](images/8ddee9e447fd808b9b062bf009dd19e2a5beb2244f3089c974c9484c573ac9ef.jpg)

<details>
<summary>bar</summary>

| Sample | AtTrpB | 3599 | 230 | Pf2B9 | PfTrpB-0B2 |
|--------|--------|------|-----|-------|------------|
| (1)    | D.A.   | D.A. | D.A.| D.A.  | D.A.       |
| (2)    |        |        | 10  | 1     |            |
| (3)    |        |        | 8   | 2     |            |
| (4)    |        | 68   | 66  | 70    | 58         |
| (5)    |        |        | 10  | 30    | 14         |
| (6)    |        |        | 22  | 8     |            |
| (7)    |        | 60   | 100 | 100   | 100        |
</details>

Fig. 4 | Reaction yields of GenSLM-TrpBs with non-natural substrates.   
A Structures of non-canonical substrates tested. B Product yields estimated by UV absorbance at the isosbestic point (277 nm). Yields are displayed using a power-law normalization with $\gamma = 0.15$ . Background activity corresponds to pUC19-containing E. coli, showing that only 5-F-indole exhibits background activity from the E. coli expression host. C Percentage of substrates accepted per TrpB, comparing GenSLM-TrpBs (clustered by sequence identity) with evolved and natural TrpBs. D Comparative yields of the two most promiscuous GenSLM-TrpBs compared to   
the most promiscuous natural enzyme (AtTrpB), the most promiscuous evolved TrpB (Pf2B9), and the industrially relevant PfTrpB-0B2. Detectable Activity is defined as when the product is measurable by mass spectrometry above background level (three standard deviations above pUC19-containing E. coli) but below UV detection on the 277 nm HPLC UV channel (see Methods for details). MaxID: maximum sequence identity to natural TrpBs. Source data are provided as a Source Data file.

230). Catalytically, however, they differed substantially. Using E. coli lysate at room temperature, both enzymes showed high product yields (94% for NdTrpB and 92% for 230). However, at 75 °C, NdTrpB activity dropped sharply to 19%, whereas 230 retained nearly full activity (94%). More strikingly, 230 exhibited significantly broader reactivity across a panel of non-canonical substrates, outperforming NdTrpB in all cases. NdTrpB showed detectable activity only with 7-cyanoindole and 5-fluoroindole, substrates previously known to be accepted by natural TrpBs $^{25}$ , and failed to produce any product with more challenging substrates (Fig. 5A). Raw chromatograms can be found in Supplementary Fig. S10.

A   
![](images/09211793eef45e2b6c6b71985861b1371a356f2004d0e863f880c290780bd674.jpg)

<details>
<summary>bar</summary>

| Compound | NdTrpB Yield (%) | 230 Yield (%) |
| --- | --- | --- |
| indole+L-Ser (RT) | 95 | 92 |
| indole+L-Ser (75°C) | 20 | 95 |
| 4-NO₂-indole+L-Ser (37°C) | 2 | 2 |
| 5-NO₂-indole+L-Ser (37°C) | 2 | 5 |
| 6-CN-indole+L-Ser (37°C) | 2 | 2 |
| 7-CN-indole+L-Ser (37°C) | 8 | 24 |
| naphthol-L-Ser (37°C) | 2 | 8 |
| indole+L-Thr (37°C) | 2 | 35 |
| 5-F-indole+L-Ser (37°C) | 30 | 62 |
</details>

B   
![](images/762b6222deaa4d974e09fba9b653eea59cda8e4c74dc102fc040e80068d2fede.jpg)

<details>
<summary>chemical</summary>

3D protein structure highlighting key amino acid residues in the COMM domain, with zoomed-in view showing detailed residue interactions.
</details>

Fig. 5 | Comparison of GenSLM-TrpB 230 and its closest natural homolog from Neobacillus drentensis (NdTrpB). A Product yields with the native substrate at room temperature and 75 °C, as well as with various non-canonical substrates. Bar heights represent the mean of technical triplicates (n = 3). Source data are provided as a Source Data file. B Structural alignment predicted by AlphaFold3 $^{55}$ (backbone   
RMSD = 0.36 Å); 230 is shown in orange, NdTrpB in green, and non-conserved residues are highlighted in purple. The close-up depicts the active site residues within 5 Å of PLP. Only one active site residue differs between the two structures; the mutation from 230 to NdTrpB is indicated.

# Discussion

Protein engineering is undergoing a major transformation driven by advances in artificial intelligence (AI), which is reshaping how enzymes are designed and optimized. AI models trained on large biological datasets can generate enzymes with remarkable diversity and functional performance $^{15,56,57}$ . While de novo protein design enables the creation of proteins able to catalyze non-natural reactions $^{58,59}$ , this approach remains limited to relatively simple reactions and is currently not applicable to highly complex systems like TrpB, whose mechanism involves two substrates, a cofactor, dynamic conformational changes, and a multistep catalytic cycle. Nevertheless, our results show that GenSLM-TrpBs were expressible, catalytically competent, stable, and broadly promiscuous. Remarkably, several GenSLM-TrpBs outperformed both natural and laboratory-evolved TrpBs on the native indole substrate, as well as on non-canonical substrates. Among the designs tested, 230 emerged as an extraordinary example. This enzyme outperforms the extensively engineered PfTrpB-OB2 in tryptophan formation at both room temperature and 75°C, while achieving comparable yield for the synthesis of 5-fluorotryptophan. Given PfTrpB-OB2's industrial relevance and its long history of optimization for stand-alone activity, the discovery of a superior, PLM-generated enzyme was both surprising and exciting. Beyond its exceptional catalytic activity, 230 also displays unprecedented substrate promiscuity, catalyzing all tested non-native reactions, a property not observed in the natural TrpBs tested. Direct comparison between 230 and its closest natural homolog (NdTrpB) showed that, although both enzymes display similar activity at room temperature, the natural homolog lacks high-temperature activity and broad substrate scope. This confirms that the versatility of 230 cannot be explained as simply reproducing a natural enzyme with similar properties.

The enhanced activity and substrate promiscuity of GenSLM-TrpBs cannot be attributed simply to their divergence from natural sequence space. Instead, GenSLM-TrpBs fall within the distribution of natural TrpBs, retaining catalytic activity and overall structure while diverging in terms of promiscuity. A detailed comparison between the structures of 230 and NdTrpB indicates that residues in the active site are well conserved, and that most mutations are located in terminal regions or within/near loop regions. These proteins nonetheless differ by 78 amino acid mutations, making it difficult to rationalize the impact of these changes, especially given that even slight sequence changes can dramatically alter activity. For example, evolved TrpBs show dramatic changes in promiscuity, even though they carry only a few mutations relative to their closest natural TrpBs. Significant changes in promiscuity profiles have also been observed under neutral evolution, where variants are selected based on retention of activity rather than improvement. Early studies by our group and Tawfik's group demonstrated that such neutral evolution can produce enzymes with drastically altered promiscuity while bearing only a few mutations relative to the parental enzymes $^{60,61}$ . For TrpB, this was demonstrated through in vivo evolution, which generated numerous variants from the same parent enzyme, each exhibiting distinct promiscuity profiles $^{31}$ .

The reasons underlying the high activity and the increased promiscuity observed in GenSLM-TrpBs are subtle and difficult to pinpoint. Multiple components of our model could influence the distribution and properties of the generated proteins, including the composition of the natural trpB database, the generative model and its pretraining, the fine-tuning strategy, and the filtering applied. Understanding how these factors shape protein properties is of great interest, as it could inform parameter choices for designing improved biocatalysts. We argue that the minimal filtering used here is unlikely to be responsible for the observed high activity and increased promiscuity. Filters were intentionally kept permissive to avoid introducing unwanted biases, and they do not substantially alter the overall distribution of sequences. Instead, the enhanced promiscuity likely arises from the generation process itself. GenSLM was pretrained on 110 million prokaryotic genes. It is also a model that operates at the codon level rather than the amino acid level, whose influence has not been comprehensively studied. Different fine-tuning strategies may produce distinct outcomes, and the fine-tuning database itself, composed solely of prokaryotic DNA sequences from BV-BRC, could also play an important role. A thorough, systematic dissection of these contributions, combined with experimental validation, would be highly challenging. We therefore encourage the community to explore similar generative approaches using alternative language models, fine-tuning strategies, and different protein families to determine whether enhanced promiscuity is an intrinsic property or if it is specific to our model and system.

Interestingly, a comparable effect has been observed in ASR, another data-driven approach that infers ancestral sequences from evolutionary data. Similar to what was observed in this study, ASR-generated proteins often exhibit higher promiscuity and stability than their modern counterparts, properties that have been successfully leveraged in protein engineering $^{48,62}$ . The origin of this effect remains unclear. While it has been attributed to the recovery of inherently more promiscuous ancestral enzymes, it may instead stem from the reconstruction methodology itself. For instance, a 2021 study suggested that ancestral sequences may actually reflect consensus-like sequences or yet-to-be-identified homologs, effectively bridging gaps in protein sequence space and raising the possibility that a similar mechanism might operate in our GenSLM-TrpBs $^{63}$ .

These results underscore the potential of AI-driven design for making new and useful enzymes. In an optimized pipeline, the entire cycle of design, gene synthesis, and experimental testing can be completed in as little as one month, providing an exceptionally rapid route to functional enzymes. Our work shows that the GenSLM-generated enzyme library combines high activity with broad substrate scope, making it an ideal starting point for the exploration of new substrates and the evolution of new enzymatic functions while reducing experimental burden. Moreover, the fact that some generated enzymes already rival or even surpass laboratory-evolved enzymes suggests that, in some cases, it could eliminate the need for directed evolution altogether, offering a formidable acceleration for biocatalyst design, a major bottleneck limiting biocatalyst use at an industrial scale.

# Methods

# General experimental methods

All chemicals were obtained from commercial suppliers and used without further purification. Analytical liquid chromatography-mass spectrometry (LC-MS) was performed using an Agilent 1260 Infinity II LC/MSD-iQ system. PCR reactions were carried out on an Eppendorf Mastercycler X50s. The 96-well deep-well plates were shaken using an INFORS HT Multitron Shaker at 220 rpm, 80% humidity at the given temperature. Isolation of plasmids was realized using the Monarch Miniprep Kit (NEB, Ipswich, MA) according to the manufacturer's protocol. All enzymes in this study contain a C-terminal 6 × His tag to enable affinity purification.

# Cloning and transformation

The pET22b(+) vector was linearized by inverse PCR using Phusion polymerase (NEB, Ipswich, MA) and primers 007 and 008 (008\_Forward: CTCGAGCACCACCACCACCACTGAGATCCGGC; 007\_Reverse: CAT ATGTATATCTCCTTCTTAAAGTTAAACAAAATTATTTC) $^{64}$ digested with DpnI (NEB, Ipswich, MA), gel-purified, and validated to ensure minimal background transformation. A total of 95 synthetic genes were synthesized by Elegen Corp. (San Carlos, CA). DNA fragments containing flanking regions (upstream: GTTTAACTTTAAGAAGGAGATATACAT; downstream: CTCGAGCACCACCATCACCACCACTGA) for Gibson assembly were received as dry residues in 96-well plates at approximately 2 $\mu$ g per well. These DNA samples were dissolved in PCR-grade water to a concentration of approximately 50 ng/ $\mu$ L. Following NEB recommendations, 1 $\mu$ L of DNA fragment was mixed with 0.5 $\mu$ L of linearized pET22b(+) (200 ng/ $\mu$ L) and 5 $\mu$ L of Gibson assembly mix in a 96-well PCR plate. The plate was sealed and incubated at 50 $^{\circ}$ C for 60 min, then placed on ice. Subsequently, 5 $\mu$ L of chemically competent E. coli T7 Express cells (NEB, Ipswich, MA) were added to each well, followed by a 20 min incubation on ice and a 10 s heat shock in a 42 $^{\circ}$ C water bath. Then, 100 $\mu$ L of Luria-Bertani (LB) medium were added to each well, and 10 $\mu$ L of the mixture were used to inoculate 500 $\mu$ L of LB containing 100 $\mu$ g/mL ampicillin (LB $_{amp}$ ) in a 96-deep-well plate and incubated at 37 $^{\circ}$ C for 16–18 h. Cultures were passaged once by reinoculating 10 $\mu$ L into fresh 500 $\mu$ L LB $_{amp}$ . Successful transformants were verified via in-house sequencing (LevSeq) $^{65}$ . Additional genes (10 GenSLM-TrpBs, NdTrpB) were synthesized by Twist Bioscience (South San Francisco, CA) and processed following a similar protocol, with the exception that transformed cells were plated on LB $_{amp}$ agar instead of being inoculated into liquid media. Plasmids were isolated from selected colonies and sent for sequencing (Transnetyx, Inc., Cordova, TN). Validated plasmids were transformed into E. coli T7 Express, and glycerol stocks were prepared for long-term storage. Plasmids encoding control and previously characterized variants were retrieved from our in-house collection and transformed using the same procedure. For screening native activity, two 96-well plates were assembled containing all GenSLM-TrpBs along with control constructs. These included wild-type TrpBs (AtTrpB, PfTrpB, TmTrpB, and SaTrpB), the evolved variant PfTrpB-OB2, the empty vector pUC19 (negative control), and a sterile well. For promiscuity screening, two additional plates were assembled by supplementing the initial set with previously engineered TrpB variants: TmTriple $^{53}$ , Tm9D8\* $^{54}$ , Pf0A9 $^{28}$ , Pf2A6 $^{28}$ , Pf2B9 $^{29}$ , TmTyrS6 $^{30}$ , and Tm9D8\* E105G $^{30}$ . Control variants were included on each plate to ensure consistent comparisons across the different plates. Glycerol stocks of all transformants were prepared and archived for long-term storage and for future inoculation.

# Analytical scale analysis in 96-well plate

Glycerol stocks were used to inoculate 300 $\mu$ L LB $_{amp}$ in 96-well plates, covered with a sterile, breathable film, and grown at 37 °C overnight. From the stationary-phase cultures, 50 $\mu$ L were transferred into 900 $\mu$ L TB containing 100 $\mu$ g/mL ampicillin (TB $_{amp}$ ) and incubated for 2 h at 37 °C prior to induction with 50 $\mu$ L of IPTG in TB $_{amp}$ (0.5 mM final). Induced cultures were incubated for 22 h at 22 °C to allow protein expression. Cells were then harvested by centrifugation (4000 × g, 5 min), and the resulting pellets were either processed immediately or stored at -20 °C for later use.

All reactions were run using E. coli lysate. For lysate preparation in 96-well plates, cell pellets were resuspended in 500 $\mu$ L of lysis buffer (100 mM KPi, pH 8.0, supplemented with 100 $\mu$ M PLP, 1 mg/mL lysozyme, 2 mM Mg $^{2+}$ , and DNase I) and incubated at 37°C for 1 h with shaking at 200 rpm. Lysis was completed via three freeze-thaw cycles ( $\geq$ 5 min in an ethanol/dry ice bath, >30 min thaw at room temperature, followed by >5 min in a 37°C water bath). Cell debris was removed by centrifugation (6000 × g, 15 min), and 300 $\mu$ L of clarified lysate were transferred to fresh 96-deep-well plates.

For the canonical L-tryptophan synthesis assay, 10 mM L-serine were added and the volume was adjusted to reach 390 $\mu$ L using 100 mM KPi buffer. Reactions were initiated by adding 10 $\mu$ L of indole (400 mM in ethanol; final cosolvent concentration 2.5%). All assays were performed in biological duplicate and incubated either at room temperature for 16 h or at 75°C for 1 h in a pre-warmed water bath. Reactions were quenched by addition of 400 $\mu$ L acetonitrile (MeCN), vortexed, and centrifuged at 6000 × g for 10 min. From the supernatant, 300 $\mu$ L were mixed with 600 $\mu$ L MeCN, clarified again by centrifugation, and 200 $\mu$ L were transferred to 96-well Agilent plates for LC-MS analysis. The final 6-fold dilution in MeCN ensured the removal of salts, proteins, and particulate matter prior to LC-MS injection.

For promiscuity screening, 10 mM L-serine or L-threonine were added and the volume was adjusted to reach 340 $\mu$ L using 100 mM KPi buffer. Reactions were initiated by the addition of 10 $\mu$ L of indole derivatives (350 mM in EtOH or DMSO; final cosolvent concentration 2.9%). Plates were incubated for 20 h at 37°C in a Kuhner Shaking incubator at 160 rpm. Reactions were quenched with 700 $\mu$ L of a 3:1 mixture of MeCN and 1 M HCl, vortexed, and centrifuged (6000 × g, 10 min). A 300 $\mu$ L aliquot of the supernatant was diluted with 600 $\mu$ L MeCN, enabling a final 6-fold dilution in MeCN, clarified by a second centrifugation, and 200 $\mu$ L were transferred to 96-well Agilent plates for LC-MS analysis.

# LC-MS screening

The worked-up samples were transferred into assay plates, sealed, and analyzed by LC-MS using a reversed-phase Poroshell 120 EC-C18 column (4.6 × 50 mm, 2.7 μm) equipped with a C18 guard column. The chromatographic method employed a solvent system of $H_{2}O/MeCN$ with 0.1% acetic acid at a flow rate of 1 mL/min. The gradient started at 5% MeCN for 0.5 min, increased linearly to 95% MeCN over 1.5 min, held at 95% for 0.7 min, then decreased back to 5% MeCN in 0.3 min, followed by a 1-min post-run equilibration. Yields for canonical reactions were quantified by UV absorbance at 277 nm, corresponding to the isosbestic point between indole and tryptophan. For promiscuity screening, standard products were prepared from previously evolved TrpBs, and yields were similarly estimated at 277 nm, as described previously $^{31}$ . When product levels were below the UV detection limit (used to quantify yield at the 277 nm HPLC channel corresponding to the isosbestic point), products were considered detected if the ion count peak area in the mass spectrometry channel exceeded three times the standard deviation of the negative control average (strain containing pUC19), thereby ensuring rigorous exclusion of background signal.

# Protein purification

For large-scale expression, single colonies were inoculated into $LB_{amp}$ and grown overnight. The following day, $TB_{amp}$ media were inoculated at a 1:100 dilution from the overnight culture and incubated at 37°C until the culture reached an $OD_{600}$ of 0.6–0.8. Protein expression was induced with 0.5 mM IPTG and allowed to proceed at 22°C for 20–22 h. Cells were harvested by centrifugation ( $5000 \times g$ , 10 min) and stored at -20°C until further use. Lysates were clarified by centrifugation (>15,000 × g, 30 min) and loaded onto 1-mL HisTrap column using an AKTA Xpress system preequilibrated with buffer A (50 mM KPi, 200 mM NaCl, 20 mM imidazole, pH 8.0). Columns were washed with 10 column volumes (CV) of buffer A and proteins were eluted using a gradient to buffer B (50 mM KPi, 200 mM NaCl, 400 mM imidazole, pH 8.0). Eluted proteins were buffer-exchanged by dialysis into 100 mM KPi pH 8.0, aliquoted, flash-frozen in liquid nitrogen, and stored at -80°C. Each aliquot was thawed only once and used on the same day. Protein concentrations were determined by absorbance at 280 nm using predicted extinction coefficients and molecular weights. Protein purity was evaluated by SDS-PAGE (Mini-PROTEAN TGX, 4–20%) using the Precision Plus Protein™ Kaleidoscope™ ladder, following the manufacturer's instructions.

# Analytical-scale analysis with pure protein

Proteins were thawed on ice and normalized to the specified concentration. Pyridoxal phosphate (PLP) was added at a fivefold molar excess relative to protein (PLP-only control does not catalyze the reaction). Reactions were prepared in 200 $\mu$ L volumes in triplicate in Eppendorf tubes, containing 10 mM indole, 20 mM L-serine, and 5% ethanol as co-solvent. For reactions at 75 ${}^{\circ}$ C, tubes were incubated in a pre-warmed water bath, while those at 25 ${}^{\circ}$ C were incubated in a Kuhner shaker incubator at 160 rpm. Upon completion, 1 mL of MeCN was added to quench the reactions, followed by vortexing and centrifugation at maximum speed for 10 min. The clarified supernatant was then used for LC-MS analysis.

# Analytical-scale analysis with lysate

To compare the activity of 230 and NdTrpB, fresh transformants were inoculated into 5 mL LB $_{amp}$ and grown overnight. The following day, 50 mL TB $_{amp}$ cultures were inoculated at a 1:100 dilution from the overnight culture and grown at 37 °C until reaching an OD of 0.6–0.8. Protein expression was induced with 0.5 mM IPTG and continued at 22 °C for 20–22 h. Cells were harvested by centrifugation (5000 × g, 10 min) and stored at -20 °C. Cell pellets were resuspended in lysis buffer at an OD of 30 (100 mM KPi, pH 8.0, 100 μM PLP, DNase I, 1 mg/ mL lysozyme, 2 mM Mg $^{2+}$ ), incubated at 37°C for 1h, and lysed by sonication (2 min, 1s on/1s off, 35% amplitude). For each reaction, 300 μL of lysate was mixed with the electrophile (L-serine or L-threonine) and the corresponding indole derivative dissolved in DMSO or ethanol to a final cosolvent concentration of 2.5%. Reactions were performed in triplicate and processed as described in the “Analytical scale analysis in 96-well plate” section.

# Melting temperature determination

Melting temperatures $(T_{m})$ were determined using a thermofluor assay with SYPRO Orange (Invitrogen, catalog no. S6650) on a Bio-Rad CFX96 Touch Real-Time PCR system. Purified enzymes were normalized to 5 $\mu$ M and supplemented with 10 $\mu$ M PLP. A total volume of 150 $\mu$ L of the protein-PLP mixture was combined with 10 $\mu$ L SYPRO Orange, 200X stock diluted from 5000X stock in assay buffer (100 mM KPi, pH 8.0). Three 50 $\mu$ L aliquots were transferred into a qPCR 96-well plate. The temperature was increased from 25 to 99°C in 0.5°C increments, holding each step for 30 seconds with fluorescence measurements taken at the end of each interval.

# Comparison between generated and natural TrpBs

GenSLM embeddings of both natural and generated TrpB sequences were used to create dimensionality reduction plots. Principal Component Analysis (PCA) and t-distributed Stochastic Neighbor Embedding (t-SNE) were performed using Scikit-Learn. Uniform Manifold Approximation and Projection (UMAP) visualizations were generated with the Python UMAP package, employing parameters n\_neighbors=15 and min\_dist=0.5, while all other settings were left at their defaults.

To assess positional variability, natural and generated sequences were aligned using MAFFT. High-gap regions were trimmed to produce a final alignment length of 408 amino acids, corresponding to the average length of natural TrpBs. Positional variability was quantified using Shannon entropy, and sequence logos were generated from this alignment using Logomaker (Bioconda).

The structures of 230 and NdTrpB were predicted using AlphaFold3 $^{55}$ using “PLP” as ccdCodes. The predicted Template Modeling score (pTM) and the interface pTM (ipTM) for both predicted enzymes are 0.95 and 0.98, respectively.

# Fine-tuning

The TrpB sequences were retrieved from the Bacterial and Viral Bioinformatics Resource Center (BV-BRC) database using EC classification number 4.2.1.20. Low-quality sequences were filtered out by keeping only sequences coming from complete genomes with less than $5\%$ contamination and that contain less than 50 contigs. Since the EC class matches both the alpha and beta subunits, only features annotated as the beta subunit were included in the final dataset. Fine-tuning was performed for 10 epochs with full parameter updates, using the standard autoregressive cross-entropy objective at the codon level. No diffusion-based hierarchical modeling or reward-guided generation was used in this stage. Following fine-tuning, the model was used to generate a batch of 10,000 trpB gene sequences, each prompted with the methionine start codon (ATG). Sequence generation employed nucleus sampling $(\mathrm{top\_p} = 0.9)$ in combination with top-k filtering $(\mathrm{top\_k} = 50)$ , with temperature set to 1.0. Generation was bounded to a maximum of 512 codon tokens, with early termination if a designated stop token was encountered. Sequences were generated in batches of 512.

# Filtering pipeline

A schematic depiction of the filters is shown in Supplementary Fig. S1. It is important to note that the order of filters is determined to maximize the novelty and functionality of the filtered sequences. The fine-tuned GenSLM generates trpB codon sequences in an autoregressive manner, conditioned on an initial token provided as a prompt. To streamline the downstream filtering process, all generated nucleotide sequences were translated into their corresponding amino acid sequences.

Start codon filter. We first filtered sequences to retain only those that begin with the canonical start token as the ATG codon. This step ensures translational initiation compatibility and reflects biological realism. All trpB-prompted sequences passed this filter.

Length filter. Next, we enforced a length constraint based on the natural trpB sequence distribution (references). Sequences were accepted if their length L satisfied:

$$
\mathcal {L} - 2 \sigma \leq L \leq \mathcal {L} + 2 \sigma , \tag {1}
$$

where $\mathcal{L}=363.55$ and $\sigma=57.91$ -statistics obtained from the references, result in a valid range of 306–421 amino acids. This filter ensures the resulting sequences remain within a functional length range typical of the protein family. Among trpB-prompted sequences, 89% passed the length filter.

Structural integrity filter. We then assessed structural integrity using ESMFold $^{43}$ . Only sequences with predicted Local Distance Difference Test (pLDDT) scores $\geq80\%$ were retained, indicating high folding confidence of the protein backbone. This filter removed sequences unlikely to adopt stable structures. Of the remaining length-filtered sequences, 93% passed the structural confidence threshold.

The autoregressive nature of GenSLM makes the initial token critical, as it influences downstream sequence generation. Additionally, maintaining sequence lengths similar to natural variants is essential, as protein function and folding are often length-dependent within a given family. Applying these filters to a batch of 5000 generated TrpBs resulted in pass rates of 95% for length and 90% for structural confidence (Fig. S1B).

Optional Filter 1: stability filter. We also evaluated Rosetta energy scores $^{66}$ as a proxy for thermodynamic stability. Although this metric can be used to remove unstable sequences, we did not apply a hard threshold in this round of selection. First, folding confidence (pLDDT) and Rosetta energy are correlated, so unstable sequences are already partly filtered. Second, strictly filtering by stability may reduce the novelty of the generated proteins and bias selection toward variants that function only under specific conditions, thus limiting potential discovery.

Sequence novelty via Max Identity. To assess novelty, we computed the maximum sequence identity (MaxID) of each filtered sequence relative to a reference set of natural TrpBs, following REF $^{19}$ . Figure S1C shows the distribution of MaxID values, where it peaks near 100% identity, reflecting the high fidelity of the generative model and the stringency of the initial filters.

Partitioning by sequence identity. To systematically explore sequence novelty, we partitioned the filtered sequences into six identity bins based on max ID: (40–50%), (50–60%), (60–70%), (70–80%), (80–90%), and (90–100%). This partitioning enables balanced sampling of sequences across different similarity levels while retaining plausible function. Figure S1C shows the population size within each bin.

Ranking by alignment score. Within each bin, we prioritized sequences using a custom Alignment Score, defined as a weighted sum of global and local pairwise alignment scores to all reference sequences. Grid search identified optimal weights: 3 for global and 8 for local alignment. Scoring used +1 for residue matches, -1 for mismatches, -0.5 for gap openings, and -0.1 for gap extensions. Sequences were ranked accordingly, and the top candidates from each bin were selected.

Optional Filter 2: active site conservation. To preserve catalytic functionality, we aligned all candidates to PfTrpB (PDB: 5dw0) using multiple sequence alignment and retained only sequences with a conserved lysine at position 82, the known catalytic residue.

Optional Filter 3: sequence diversity. To ensure diversity among final candidates, we clustered sequences using BLAST at a 70% sequence similarity threshold and selected only one representative per cluster. This step promotes coverage of distinct sequence families and reduces redundancy.

Final selection. All sequences with $>90\%$ identity to any natural variant were excluded. From the remaining identity bins, we selected 30 sequences with 80–90% MaxID, 40 with 70–80%, 20 with 60–70%, 10 with 50–60%, and 5 with 40–50%, totaling 105 sequences. All sequences were codon-optimized for E. coli expression. The ordered DNA sequences are provided in Supplementary Data 1.

# Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

# Data availability

The datasets generated and analyzed during this study, including the reference TrpB sequences, the fine-tuning dataset, and the final selected candidate sequences, are publicly available in the GitHub repository at https://github.com/Al-ProteinDesign/GenSLM-TrpB/. The DNA sequences selected for experimental validation are provided in the Supplementary Information, along with their sources. These data constitute the minimum dataset required to interpret, verify, and extend the findings of this study. Source data are provided with this paper.

# Code availability

The code used to implement the computational filtering pipeline, the pretrained GenSLM model, and the fine-tuned GenSLM checkpoints is publicly available in the same GitHub repository at https://github.com/AI-ProteinDesign/GenSLM-TrpB/ under the MIT license and can be used to reproduce the analyses reported in this study.

# References

1. Winkler, C. K., Schrittwieser, J. H. & Kroutil, W. Power of biocatalysis for organic synthesis. ACS Cent. Sci. 7, 55–71 (2021).   
2. Truppo, M. D. Biocatalysis in the pharmaceutical industry: the need for speed. ACS Med. Chem. Lett. 8, 476–480 (2017).   
3. Huisman, G. 9.16 Enzyme Evolution as a Tool for Creating Improved Catalysts for Large-Scale Organic Synthesis. In Comprehensive Organic Synthesis (Second Edition), 421–437 (Elsevier, 2014).   
4. Adams, J. P., Brown, M. J., Diaz-Rodriguez, A., Lloyd, R. C. & Roiban, G.-D. Biocatalysis: a pharma perspective. Adv. Synth. Catal. 361, 2421–2432 (2019).   
5. Wu, S., Snajdrova, R., Moore, J. C., Baldenius, K. & Bornscheuer, U. T. Biocatalysis: enzymatic synthesis for industrial applications. Angew. Chem. Int. Ed. 60, 88–119 (2021).   
6. Zhong, Z. et al. Automated continuous evolution of proteins in vivo. ACS Synth. Biol. 9, 1270–1276 (2020).   
7. Yu, T., Boob, A. G., Singh, N., Su, Y. & Zhao, H. In vitro continuous protein evolution empowered by machine learning and automation. Cell Syst. 14, 633–644 (2023).

8. Yang, J. et al. Active learning-assisted directed evolution. Nat. Commun. 16, 714 (2025).   
9. Yang, J., Li, F.-Z. & Arnold, F. H. Opportunities and challenges for machine learning-assisted enzyme engineering. ACS Cent. Sci. 10, 226–241 (2024).   
10. Tawfik, O. K. & S, D. Enzyme promiscuity: a mechanistic and evolutionary perspective. Annu. Rev. Biochem. 79, 471–505 (2010).   
11. Reisenbauer, J. C., Sicinski, K. M. & Arnold, F. H. Catalyzing the future: recent advances in chemical synthesis using enzymes. Curr. Opin. Chem. Biol. 83, 102536 (2024).   
12. Chen, K. & Arnold, F. H. Engineering new catalytic activities in enzymes. Nat. Catal. 3, 203–213 (2020).   
13. Ruffolo, J. A. & Madani, A. Designing proteins with language models. Nat. Biotechnol. 42, 200–202 (2024).   
14. Ferruz, N. & Höcker, B. Controllable protein design with language models. Nat. Mach. Intell. 4, 521–532 (2022).   
15. Albanese, K. I., Barbe, S., Tagami, S., Woolfson, D. N. & Schiex, T. Computational protein design. Nat. Rev. Methods Prim. 5, 13 (2025).   
16. Nijkamp, E., Ruffolo, J. A., Weinstein, E. N., Naik, N. & Madani, A. Progen2: exploring the boundaries of protein language models. Cell Syst. 14, 968–978 (2023).   
17. Ferruz, N., Schmidt, S. & Höcker, B. Protgpt2 is a deep unsupervised language model for protein design. Nat. Commun. 13, 4348 (2022).   
18. Yang, J., Bhatnagar, A., Ruffolo, J. A. & Madani, A. Function-guided conditional generation using protein language models with adapters. Preprint at https://arxiv.org/abs/2410.03634 (2025).   
19. Madani, A. et al. Large language models generate functional protein sequences across diverse families. Nat. Biotechnol. 41, 1099–1106 (2023).   
20. Munsamy, G. et al. Conditional language models enable the efficient design of proficient enzymes. Preprint at https://www.biorxiv.org/content/early/2024/05/05/2024.05.03.592223 (2024).   
21. Hayes, T. et al. Simulating 500 million years of evolution with a language model. Science eads0018 (2025).   
22. Nguyen, E. et al. Sequence modeling and design from molecular to genome scale with evo. Science 386, eado9336 (2024).   
23. Zvyagin, M. et al. Genslms: Genome-scale language models reveal SARS-CoV-2 evolutionary dynamics. Int. J. High. Perform. Comput. Appl. 37, 683–705 (2023).   
24. Dunn, M. F. Allosteric regulation of substrate channeling and catalysis in the tryptophan synthase bienzyme complex. Arch. Biochem. Biophys. 519, 154–166 (2012).   
25. Watkins-Dulaney, E., Straathof, S. & Arnold, F. Tryptophan synthase: biocatalyst extraordinaire. ChemBioChem 22, 5–16 (2021).   
26. Buller, A. R. et al. Directed evolution of the tryptophan synthase $\beta$ -subunit for stand-alone function recapitulates allosteric activation. Proc. Natl. Acad. Sci. 112, 14599–14604 (2015).   
27. Dick, M., Sarai, N. S., Martynowycz, M. W., Gonen, T. & Arnold, F. H. Tailoring tryptophan synthase trpb for selective quaternary carbon bond formation. J. Am. Chem. Soc. 141, 19817–19822 (2019).   
28. Romney, D. K., Murciano-Calles, J., Wehrmüller, J. E. & Arnold, F. H. Unlocking reactivity of trpb: a general biocatalytic platform for synthesis of tryptophan analogues. J. Am. Chem. Soc. 139, 10769–10776 (2017).   
29. Herger, M. et al. Synthesis of $\beta$ -branched tryptophan analogues using an engineered subunit of tryptophan synthase. J. Am. Chem. Soc. 138, 8388–8391 (2016).   
30. Almhjell, P. J. et al. The $\beta$ -subunit of tryptophan synthase is a latent tyrosine synthase. Nat. Chem. Biol. 20, 1086–1093 (2024).   
31. Rix, G. et al. Scalable continuous evolution for the generation of diverse enzyme variants encompassing promiscuous activities. Nat. Commun. 11, 5644 (2020).   
32. McDonald, A. D., Perkins, L. J. & Buller, A. R. Facile in vitro biocatalytic production of diverse tryptamines. ChemBioChem 20, 1939–1944 (2019).

33. Maria-Solano, M. A., Iglesias-Fernández, J. & Osuna, S. Deciphering the allosterically driven conformational ensemble in tryptophan synthase evolution. J. Am. Chem. Soc. 141, 13049–13056 (2019).   
34. Maria-Solano, M. A., Kinateder, T., Iglesias-Fernández, J., Sterner, R. & Osuna, S. In silico identification and experimental validation of distal activity-enhancing mutations in tryptophan synthase. ACS Catal. 11, 13733–13743 (2021).   
35. Kinateder, T., Drexler, L., Duran, C., Osuna, S. & Sterner, R. A naturally occurring standalone trpB enzyme provides insights into allosteric communication within tryptophan synthase. Protein Sci. 34, e70103 (2025).   
36. Busch, F. et al. Ancestral tryptophan synthase reveals functional sophistication of primordial enzyme complexes. Cell Chem. Biol. 23, 709–715 (2016).   
37. Schupfner, M., Straub, K., Busch, F., Merkl, R. & Sterner, R. Analysis of allosteric communication in a multienzyme complex by ancestral sequence reconstruction. Proc. Natl. Acad. Sci. 117, 346–354 (2020).   
38. Ohata, M. et al. Synthesis of l-tryptophan analogs by ancestral l-tryptophan synthase $\beta$ -subunit with high organic solvent tolerance. ChemCatChem e01027 (2025).   
39. Li, H. et al. Total synthesis of enlicitide decanoate. J. Am. Chem. Soc. 147, 11036–11048 (2025).   
40. Pickett, B. E. et al. Vipr: an open bioinformatics database and analysis resource for virology research. Nucleic Acids Res. 40, D593–D598 (2012).   
41. Joshi, M. et al. Spanbert: Improving pre-training by representing and predicting spans. Trans. Assoc. Comput. Linguist. 8, 64–77 (2020).   
42. Johnson, S. R. et al. Computational scoring and experimental evaluation of enzymes generated by neural networks. Nat. Biotechnol. 43, 396–405 (2025).   
43. Lin, Z. et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. Science 379, 1123–1130 (2023).   
44. Ahmed, S. A., McPhie, P. & Miles, E. W. A thermally induced reversible conformational transition of the tryptophan synthase subunit probed by the spectroscopic properties of pyridoxal phosphate and by enzymatic activity. J. Biol. Chem. 271, 8612–8617 (1996).   
45. Tang, S., Tao, J. & Li, Y. Challenges and solutions for the downstream purification of therapeutic proteins. Antib. Ther. 7, 1–12 (2024).   
46. Cao, E., Chen, Y., Cui, Z. & Foster, P. R. Effect of freezing and thawing rates on denaturation of proteins in aqueous solutions. Biotechnol. Bioeng. 82, 684–690 (2003).   
47. Copley, S. D. Shining a light on enzyme promiscuity. Curr. Opin. Struct. Biol. 47, 167–175 (2017).   
48. Gardner, J. M., Biler, M., Risso, V. A., Sanchez-Ruiz, J. M. & Kamerlin, S. C. Manipulating conformational dynamics to repurpose ancient proteins for modern catalytic functions. ACS Catal. 10, 4863–4870 (2020).   
49. Scheele, R. A. et al. Ultrahigh throughput evolution of tryptophan synthase in droplets via an aptamer sensor. ACS Catal. 14, 6259–6271 (2024).   
50. Goss, R. J. & Newill, P. L. A convenient enzymatic synthesis of l-halotryptophans. Chem. Commun. 4924–4925 (2006).   
51. Winn, M., Roy, A. D., Grüschow, S., Parameswaran, R. S. & Goss, R. J. A convenient one-step synthesis of l-aminotryptophans and improved synthesis of 5-fluorotryptophan. Bioorg. Med. Chem. Lett. 18, 4508–4510 (2008).   
52. Smith, D. R. et al. The first one-pot synthesis of l-7-iodotryptophan from 7-iodoindole and serine, and an improved synthesis of other l-7-halotryptophans. Org. Lett. 16, 2622–2625 (2014).   
53. Murciano-Calles, J., Romney, D. K., Brinkmann-Chen, S., Buller, A. R. & Arnold, F. H. A panel of trpb biocatalysts derived from tryptophan

synthase through the transfer of mutations that mimic allosteric activation. Angew. Chem. Int. Ed. 55, 11577–11581 (2016).   
54. Boville, C. E., Romney, D. K., Almhjell, P. J., Sieben, M. & Arnold, F. H. Improved synthesis of 4-cyanotryptophan and other tryptophan analogues in aqueous solvent using variants of trpb from thermotoga maritima. J. Org. Chem. 83, 7447–7452 (2018).   
55. Abramson, J. et al. Accurate structure prediction of biomolecular interactions with alphafold 3. Nature 630, 493–500 (2024).   
56. Wen, S., Zheng, W., Bornscheuer, U. T. & Wu, S. Generative artificial intelligence for enzyme design: Recent advances in models and applications. Curr. Opin. Green. Sustain. Chem. 52, 101010 (2025).   
57. Jurich, C., Shao, Q., Ran, X. & Yang, Z. J. Physics-based modeling in the new era of enzyme engineering. Nat. Comput. Sci. 5, 279–291 (2025).   
58. Hou, K. et al. De novo design of porphyrin-containing proteins as efficient and stereoselective catalysts. Science 388, 665–670 (2025).   
59. Lauko, A. et al. Computational design of serine hydrolases. Science 388, eadu2454 (2025).   
60. Bloom, J. D., Romero, P. A., Lu, Z. & Arnold, F. H. Neutral genetic drift can alter promiscuous protein functions, potentially aiding functional evolution. Biol. Direct 2, 17 (2007).   
61. Amitai, G., Gupta, R. D. & Tawfik, D. S. Latent evolutionary potentials under the neutral mutational drift of an enzyme. HFSP J. 1, 67 (2007).   
62. Spence, M. A., Kaczmarski, J. A., Saunders, J. W. & Jackson, C. J. Ancestral sequence reconstruction for protein engineers. Curr. Opin. Struct. Biol. 69, 131–141 (2021).   
63. Buchholz, P. C., Van Loo, B., Eenink, B. D., Bornberg-Bauer, E. & Pleiss, J. Ancestral sequences of a large promiscuous enzyme family correspond to bridges in sequence space in a network representation. J. R. Soc. Interface 18, 20210389 (2021).   
64. Gao, S. et al. Enzymatic nitrogen incorporation using hydroxylamine. J. Am. Chem. Soc. 145, 20196–20201 (2023).   
65. Long, Y. et al. Levseq: Rapid generation of sequence-function data for directed evolution and machine learning. ACS Synth. Biol. 14, 230–238 (2024).   
66. Rohl, C. A., Strauss, C. E., Misura, K. M. & Baker, D. Protein structure prediction using rosetta. In Methods in Enzymology, Vol. 383, 66–93 (Elsevier, 2004).

# Acknowledgements

This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of Basic Energy Sciences, under Award Number DE-SC0022218. This report was prepared as an account of work sponsored by an agency of the United States Government. Neither the United States Government nor any agency thereof, nor any of their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness, or usefulness of any information, apparatus, product, or process disclosed, or represents that its use would not infringe privately owned rights. Reference herein to any specific commercial product, process, or service by trade name, trademark, manufacturer, or otherwise does not necessarily constitute or imply its endorsement, recommendation, or favoring by the United States Government or any agency thereof. The views and opinions of authors expressed herein do not necessarily state or reflect those of the United States Government or any agency thereof. T.L. gratefully acknowledges financial support for this research by the Fulbright Program, which is sponsored by the U.S. Department of State and the Franco-American Commission - Fulbright France. Its contents are solely the responsibility of the author and do not necessarily represent the official views of the Fulbright Program, the Government of the United States, or the Franco-American Commission. A.A. is supported by the Bren Endowed Chair and the Schmidt AI2050 Senior Fellowship. A.A. and A.T. further acknowledge support from the Eric & Wendy Schmidt Fund for Strategic Innovation (Award G-23-65858). A.T. also acknowledges funding from the U.S. Department of Energy (Award SC00022218) and from the Margot and Tom Pritzker Foundation through a subaward from the University of Chicago (Award ORS000086). The authors thank Sabine Brinkmann-Chen for critical reading of the manuscript. The authors also thank Kyle Hippe for helping with extracting and filtering the TrpB sequences and Ariane Mora for checking the integrity of the sequences.

# Author contributions

T.L. conceived the experimental study and performed the wet-lab experiments, AF3 modeling, and biostatistical analysis, wrote the manuscript, and combined the editing. A.T. was in charge of the machine learning, including model fine-tuning, data collection and filtering pipeline, and helped with editing. G.D. contributed to model fine-tuning and data collection. J.Y. provided general advice, performed quality control and helped with editing. V.B. helped in the design of the filtering pipeline. S.K. and M.H. coordinated DNA synthesis. A.R. provided resources, supervision, and funding. A.A. contributed resources, manuscript editing, supervision, and funding. F.H.A. oversaw the project, provided resources and funding, and contributed to manuscript editing and supervision.

# Competing interests

The authors declare no competing interests.

# Additional information

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41467-026-68384-6.

Correspondence and requests for materials should be addressed to Anima Anandkumar or Frances H. Arnold.

Peer review information Nature Communications thanks Yu-Fei Ao, and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. A peer review file is available.

Reprints and permissions information is available at http://www.nature.com/reprints

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2026