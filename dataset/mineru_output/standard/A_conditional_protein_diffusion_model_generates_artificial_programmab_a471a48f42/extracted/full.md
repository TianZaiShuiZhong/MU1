ARTICLE OPEN

Check for updates

# A conditional protein diffusion model generates artificial programmable endonuclease sequences with enhanced activity

Bingxin Zhou $^{1,2,9}$ , Lirong Zheng $^{1,8,9✉}$ , Banghao Wu $^{1,3,9}$ , Kai Yi $^{4}$ , Bozitao Zhong $^{ID}$ $^{1}$ , Yang Tan $^{1}$ , Qian Liu $^{3}$ , Pietro Liò $^{5✉}$ and Liang Hong $^{1,2,6,7✉}$

© The Author(s) 2024

Deep learning-based methods for generating functional proteins address the growing need for novel biocatalysts, allowing for precise tailoring of functionalities to meet specific requirements. This advancement leads to the development of highly efficient and specialized proteins with diverse applications across scientific, technological, and biomedical fields. This study establishes a pipeline for protein sequence generation with a conditional protein diffusion model, namely CPDiffusion, to create diverse sequences of proteins with enhanced functions. CPDiffusion accommodates protein-specific conditions, such as secondary structures and highly conserved amino acids. Without relying on extensive training data, CPDiffusion effectively captures highly conserved residues and sequence features for specific protein families. We applied CPDiffusion to generate artificial sequences of Argonaute (Ago) proteins based on the backbone structures of wild-type (WT) Kurthia massiliensis Ago (KmAgo) and Pyrococcus furiosus Ago (PfAgo), which are complex multi-domain programmable endonucleases. The generated sequences deviate by up to nearly 400 amino acids from their WT templates. Experimental tests demonstrated that the majority of the generated proteins for both KmAgo and PfAgo show unambiguous activity in DNA cleavage, with many of them exhibiting superior activity as compared to the WT. These findings underscore CPDiffusion's remarkable success rate in generating novel sequences for proteins with complex structures and functions in a single step, leading to enhanced activity. This approach facilitates the design of enzymes with multi-domain molecular structures and intricate functions through in silico generation and screening, all accomplished without the need for supervision from labeled data.

Cell Discovery; https://doi.org/10.1038/s41421-024-00728-2

# INTRODUCTION

Deep learning-assisted functional protein design represents an innovative and promising approach that expedites and enhances the creation of novel proteins $^{1,2}$ . By harnessing the power of deep learning, researchers are empowered to generate novel proteins with bespoke functions tailored to specific criteria $^{3-5}$ . The integration of deep learning in generating novel proteins offers opportunities to produce proteins with highly desired properties, such as higher stability, stronger binding affinity, and greater enzymatic activity. The exceptional capability of deep learning to generate and refine a diverse array of potential protein structures pushes the boundaries of protein engineering and discovery to new horizons. This expansion in scope offers opportunities for the creation of proteins with unique and valuable functionalities. Meanwhile, generating novel protein sequences of specific functions significantly augments researchers' options, enabling the possibility of identifying protein candidates with superior activity and stability. Furthermore, the pool of diverse generated novel protein sequences enriches the library of the studied protein family over limited natural sequences. Such an augmentation not only supplements the resources available for the analysis and comprehension of proteins but also serves to provide an expanded group of protein templates for engineering toward enhanced functionality. At present, several prominent deep learning models have been applied in designing novel protein sequences of desired function $^{6-9}$ . One issue pertains to the extensive parameters of existing models, demanding a large amount of high-quality real-world data for training and fine-tuning, with substantial computational resources for deploying and inferencing. Meanwhile, extra efforts are required to experiment on the designed proteins by these models to discover a small subset of generated proteins that are soluble within buffers or display adequate bioactivity. Remarkably, the proteins tested in these researches tend to target relatively simple proteins

$^{1}$ Institute of Natural Sciences, Shanghai Jiao Tong University, Shanghai, China. $^{2}$ Shanghai National Center for Applied Mathematics (SJTU center), Shanghai Jiao Tong University, Shanghai, China. $^{3}$ School of Life Sciences and Biotechnology, Shanghai Jiao Tong University, Shanghai, China. $^{4}$ School of Mathematics and Statistics, University of New South Wales, Sydney, NSW, Australia. $^{5}$ Department of Computer Science and Technology, University of Cambridge, Cambridge, UK. $^{6}$ Zhangjiang Institute for Advanced Study, Shanghai Jiao Tong University, Shanghai, China. $^{7}$ Shanghai Artificial Intelligence Laboratory, Shanghai, China. $^{8}$ Present address: Department of Cell and Developmental Biology & Michigan Neuroscience Institute, University of Michigan Medical School, Ann Arbor, MI, USA. $^{9}$ These authors contributed equally: Bingxin Zhou, Lirong Zheng, Banghao Wu.

email: Irzheng@umich.edu; pl219@cam.ac.uk; hongl3liang@sjtu.edu.cn

Received: 2 August 2024 Accepted: 13 August 2024

Published online: 10 September 2024 in structure with a single domain, indicative of their simple functionality and obstacles generalizing to broader proteins or protein families. These collective challenges underscore the intricate nature of establishing new deep learning models to design novel sequences of proteins with multi-domain structures and complex functions.

a   
![](images/10ad2c5d901de76f678e050b55a85a3549a3ba33e51c78e88c9f8c2213df8d59.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["Original pAgo"] --> B["step=0"]
    B --> C["step=t Forward Diffusion"]
    C --> D["step=T"]
    E["Generated pAgo"] --> F["Sampling"]
    F --> G["Reverse Diffusion"]
    G --> H["step=0"]
    H --> I["step=t"]
    I --> J["step=T"]
    K["Functional Protein Synthesis And Characterization"] --> L["Plasmid"]
    L --> M["Transfection"]
    M --> N["Expression Purification"]
    N --> O["Biochemical Assay"]
```
</details>

d   
![](images/38cd843d3938a0ed9fa15eca8354bf5a557cc7ca5407e9d1319f48920c9b3fe9.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["Transition Matrix"] -->|f(H)| B["Secondary Structure"]
    C["RH + t"] --> D["Transition Matrix"]
    E["Rf(H) + t"] --> F["Secondary Structure"]
    G["f(RH + t)"] --> H["Transition Matrix"]
    I["Backbone"] --> J["Secondary Structure"]
```
</details>

Fig. 1 Workflow of CPDiffusion for designing novel mesophilic pAgo sequences. Arrows show the information flow among different components. a The WT pAgo was processed to extract AA-level graph representation with biochemical and topological properties of the molecule (See Supplementary Data, Section 1). b At the forward diffusion process, every AA type in the pAgo protein was corrupted in T steps following some transition probability matrix to gradually reach uniform distribution (see Supplementary Data, Section 2.1). c The reverse diffusion process started from randomly sampling each AA across the 20 AA types with a uniform distribution, following a progressive denoising process. d The denoising process was guided by conditions, including the backbone template and secondary structure from the WT pAgo, and the transition matrix (see Supplementary Data, Section 2.2). In particular, the propagation function $f(\cdot)$ was fitted by an equivariant graph convolutional layer that guarantees SE(3) equivariance with arbitrary rotation R and translation t. e A set of protein sequences were sampled from the learned distribution at denoising step 0, which was then screened based on the predicted pLDDT by AlphaFold2 $^{39}$ . f The candidates were confirmed by wet experimental synthesis, characterization, and evaluation.

As an emerging tool for generating diverse samples from complex distributions $^{10-14}$ , denoising diffusion probabilistic models (DDPMs) stand out as natural and strong candidates for generating novel protein sequences. In the present task, identifying sequentially dissimilar proteins with desired structures or functions is of great significance. This requirement can be satisfied by the design philosophy of DDPMs, which assembles trainable neural network layers to progressively denoise artificial perturbations of defined noise distribution and reveal the original data distribution $^{9,15-19}$ . Through iterative denoising steps aligned with specific objectives, DDPMs unravel the implicit mapping rules connecting a protein's sequence and structure to its functions. Moreover, the denoising process can be conditioned on specific structural preferences or other characteristics of the protein of interest, guiding the output sampling distribution toward favorable directions. Consequently, a trained DDPM possesses the remarkable capability to generate diverse protein sequences conditioned by a set of desired properties tailored for the specific functionality.

This study practiced the DDPM methodology to generate novel sequences for programmable endonucleases called prokaryotic Argonaute (pAgo) proteins. pAgo protein is a class of endonucleases that play a crucial role in DNA interference in prokaryotes, and has gained significant attention in the field of biotechnology and bioengineering $^{20-25}$ . Their remarkable ability to target and cleave specific single-strand DNA/RNA sequences has led to important applications in diagnostics, which enables the design of molecular diagnostic assays for detecting and quantifying nucleic acid sequences associated with pathogens

or cancer-related mutations $^{21,23}$ . These assays offer improved early detection and precise treatment of diseases. Moreover, pAgo proteins exhibit high affinity to substrates and specific recognition of target sequences, making them valuable tools for imaging $^{26-28}$ and genes editing $^{29}$ . Mesophilic pAgo proteins are considered candidates for integration into isothermal nucleic acid-based detection and gene editing techniques $^{25,30,31}$ . However, their potential applicability is hindered by their low DNA cleavage activity. Thus, strategies are desired to enhance the enzymatic function of pAgo proteins at ambient conditions. In this context, we introduce a function-oriented design scheme using conditional protein diffusion (CPDiffusion) for sequence generation. CPDiffusion identifies a valid space of artificial pAgo sequences by learning implicit facilitation rules from a diverse set of data, including all different types of proteins with experimentally solved structures and a small set of approximately 700 wild-type (WT) pAgo proteins. We generated two sets of long Ago proteins based on the backbones of Kurthia massiliensis Ago (KmAgo) and Pyrococcus furiosus Ago (PfAgo) $^{32,33}$ . KmAgo is a mesophilic pAgo protein that can use both DNA and RNA as guide to cleave DNA and RNA, while PfAgo is a hyperthermophilic pAgo protein that can only use DNA as guide to cleave DNA and only functions at high temperatures in nature. Both of them have six structural domains and are nearly 800 amino acids in length. After an efficient training and screening procedure (Fig. 1), CPDiffusion delivers 27 novel artificial KmAgos (Km-APs) and 15 Pf-APs. They share 50%–70% similarity in sequence identity compared to the template WT. The sequence identity of APs is less than 40% compared to other WT proteins from NCBI (except for the template). Unlike classic rational design methods, the entire process of model training and inference requires minimum expert guidance. Yet, when optimizing on a particular protein, CPDiffusion learns to automatically identify highly conserved regions while letting the remaining regions be highly variant.

We validated the enzymatic function and thermostability of CPDiffusion-designed pAgo proteins by biophysical and biochemical assays. Protein expression and purification experiments revealed successful expression and solubility of all 27 Km-APs. Significantly, 24 Km-APs displayed single-strand DNA (ssDNA) cleavage activity, with 20 of these sequences demonstrating superior ssDNA cleavage activity compared to the WT KmAgo. Meanwhile, all 15 Pf-APs were expressed and soluble in the buffer, displaying unambiguous ssDNA cleavage activity at 45 °C, and the melting temperature shifts from 100 °C to 50 °C. Among these 15 Pf-APs, 6 Pf-APs (at 45 °C) exhibited even greater activity than WT PfAgo at 95 °C, with the enzymatic activity of the best Pf-AP being twice as high as that of the latter. The generation of novel programmable endonucleases by CPDiffusion with greatly enhanced activity at the ambient condition holds great practical value for easy-to-implement and high-throughput screening methods in gene editing and molecular diagnostics $^{25,31,34}$ . Moreover, the high success rate of CPDiffusion in generating novel sequences for large complex proteins, such as pAgo proteins with enzymatic function enhancement, represents a significant advancement in protein design and engineering for biomedical, biotechnological, and environmental applications.

# RESULTS

CPDiffusion trains a denoising diffusion model with 4 million learnable parameters from natural protein structures. The model assigns categorical noise distributions to amino acids (AAs) and learns their distribution via a conditional reverse diffusion. The overall construction of CPDiffusion is provided in the Materials and methods section and Supplementary Data, Sections 2 and 3. For baseline comparison, we trained a base model with \~20,000 crystal structures from CATH 4.2 $^{35,36}$ to learn sequence patterns from the conformation of protein structures. We validated the generative performance of the base model with the inverse folding task on several open test benchmarks spanning CATH 4.2, TS50, and T500. In the application of generating novel pAgo sequences, we trained CPDiffusion to learn the conservative patterns of Ago proteins on top of the general protein construction rules with WT proteins from CATH 4.2. We deliberately included a set of 693 WT proteins from the pAgo family to bias the model towards understanding pAgo proteins $^{37}$ ; the template protein used for generation was excluded from the full set of 694 pAgo datasets. The training with additional pAgo family proteins enhances the model's ability to generate sequences with desired AA composition patterns (Supplementary Data, Section 5).

Compared to the existing baseline methods, CPDiffusion generates reliable sequences with higher recovery rates and better sequence diversity (Supplementary Data, Section 4). The additional conditions, such as secondary structure and transition matrix, further attribute to an enhancement of CPDiffusion in recovering the distribution of protein sequences (Supplementary Fig. S3). Particularly, in the case of design sequences for pAgo proteins, CPDiffusion exhibits a significant advantage over baseline methods, such as ProteinMPNN. It did a notably better job of preserving biologically meaningful AA properties for proteins, such as polar AAs. This property is pivotal for protein stability and protein-nucleic acid interactions (Supplementary Fig. S4), yet ProteinMPNN misgenerated many polar AAs with opposite charges, potentially damaging the functionality of the generated proteins. Furthermore, the trained CPDiffusion successfully generated the catalytic tetrads in the PIWI domain, whereas ProteinMPNN failed (Supplementary Figs. S5 and S6). Accurately generating catalytic tetrads is crucial for ensuring the functional integrity of the proteins in cleaving the target nucleic acids, and misgeneration of any AA within the tetrads designed for the studied pAgo proteins would directly result in failure of their function $^{38}$ .

# Screening workflow for generative Ago sequences

The trained CPDiffusion was applied to generate 100 pAgo sequences guided by the KmAgo template with $< 70\%$ sequence identity to the template. An initial structure-based screening is next processed to reduce the experimental workload. Given the structural conservation of pAgo proteins, we adopted AlphaFold2 $^{39}$ to assess the quality of the new sequences by their structural prediction confidence with respect to the template KmAgo. Initially, the overall predicted Local Distance Difference Test (pLDDT) scores of the generated sequences were compared against each other, where the generated samples with their overall pLDDT scores lower than one standard deviation below the average performance among 100 samples were eliminated (Fig. 2a, top panel). Next, the residue-level discrepancies of generated samples and WT KmAgo were measured by $\sigma(\Delta pLDDT)$ (Fig. 2a, middle panel) and count(| $\Delta pLDDT| > 10$ ) (Fig. 2a, bottom panel), where $\Delta pLDDT = pLDDT_{AP_i} - pLDDT_{WT}$ describes per-residue pLDDT difference between the generated and WT KmAgo sequences. The former calculates the volatility of per-residue pLDDT difference between APs and the WT. As we desired sequences with a smaller inconsistency with their WT template, those with $\sigma(\Delta pLDDT)$ exceeding one standard deviation above the average inconsistency were removed. The last criterion disposes sequences of more than 93 AA positions that have $\Delta pLDDT$ larger than 10. Similarly, the threshold 93 was taken from one standard deviation above the average.

The three initial screening criteria outlined above led to the exclusion of $\sim$ 30 of 100 generated sequences. A more refined analysis was pursued subsequently by comparing the pLDDT scores of generated sequences and WT KmAgo at the residue level. Eventually, we selected 27 Km-APs (the sequences are listed in Supplementary Tables S5–S13) that exhibit high consistency in local structures (predicted by AlphaFold2) with WT KmAgo (Fig. 2b; Supplementary Figs. S8–S34). Example pLDDT curves of excluded APs are shown in Supplementary Figs. S35–S40 for comparison, where they all exhibit certain levels of local inconsistency. Additionally, the selected Km-APs underwent structural alignment with the WT KmAgo to confirm their structural similarity (Supplementary Fig. S42). The structural discrepancy was also quantified using Root Mean Square Deviation (RMSD) and Template Modeling (TM) scores (Supplementary Fig. S41), where the RMSD values of all 27 selected proteins compared with WT KmAgo are below 3 Å, falling within the resolution range typically observed in X-ray crystallography of pAgo protein $^{38,40,41}$ . Meanwhile, TM scores of all Km-APs are above 0.9, suggesting an identical 3D structure of the generated and WT KmAgo. The high structural consistency was not only observed in the 27 chosen Km-APs but also for all CPDiffusion-generated sequences. As summarized in Fig. 2c, both Km-APs (red) and CPDiffusion-generated raw sequences (yellow) exhibited low RMSD and high TM scores. In other words, the screening procedure selects the most confident protein sequences for testing rather than attempting to predict and filter out inactive samples. In addition to high structural consistency, the generated protein sequences also demonstrate high sequential diversity. As displayed in Fig. 2c (the right two panels), the 27 Km-APs are 50%–70% similar to WT KmAgo and 30%–40% similar to all WT proteins included in the NCBI Non-Redundant (NR) database $^{42}$ . Moreover, the pairwise identity among these generated Km-APs ranges from 40% to 70%. More detailed statistics can be found in Supplementary Figs. S44–S47.

The overall procedure of generating and screening remains the same for PfAgo. In total, we selected 15 Pf-APs from 50 generated sequences based on the WT PfAgo template (see Supplementary Data, Section 6.4). Similar to Km-APs, the 15 Pf-APs also exhibit high consistency in structure construction. All TM scores are above 0.97, and all RMSD scores are below 1 Å (Supplementary Fig. S83). The sequence identities are \~60% compared to WT PfAgo and \~40% compared to non-PfAgo proteins (Supplementary Figs. S86–S88). The sequences for experimental examination are listed in Supplementary Tables S19–S23.

![](images/ab58c0764f73e5092c60d4c16f7fa24a54cd3199d3ed8bcbe56a23c00bafb989.jpg)

![](images/74c6361a39b23cacc147dc5f66ef4d529de3306cec238519c919d0c6f10111e8.jpg)

![](images/6b8ac459a07d068634f6200a4d989443b0026e7f08634e8912d19202a2d42f5d.jpg)

![](images/df24d65de811f9b2a675ed024fb76033da1c341c23e216d746015e970b26f55f.jpg)

<details>
<summary>line</summary>

| Time Point | Km-APs (27) | WT KmAgo |
| ---------- | ----------- | -------- |
| 1          | 95          | 94       |
| 2          | 85          | 83       |
| 3          | 90          | 88       |
| 4          | 88          | 86       |
| 5          | 92          | 90       |
| 6          | 87          | 85       |
| 7          | 91          | 89       |
| 8          | 89          | 87       |
| 9          | 93          | 91       |
| 10         | 86          | 84       |
| 11         | 94          | 92       |
| 12         | 84          | 82       |
| 13         | 95          | 93       |
| 14         | 83          | 81       |
| 15         | 96          | 94       |
| 16         | 82          | 80       |
| 17         | 97          | 95       |
| 18         | 81          | 79       |
| 19         | 98          | 96       |
| 20         | 80          | 78       |
| 21         | 99          | 97       |
| 22         | 82          | 80       |
| 23         | 100         | 98       |
| 24         | 83          | 81       |
| 25         | 101         | 99       |
| 26         | 84          | 82       |
| 27         | 102         | 91       |
| 28         | 85          | 83       |
| 29         | 103         | 92       |
| 30         | 86          | 84       |
| 31         | 104         | 93       |
| 32         | 87          | 85       |
| 33         | 105         | 94       |
| 34         | 88          | 86       |
| 35         | 106         | 95       |
| 36         | 89          | 87       |
| 37         | 107         | 96       |
| 38         | 90          | 88       |
| 39         | 108         | 97       |
| 40         | 91          | 90       |
| 41         | 109         | 98       |
| 42         | 92          | 91       |
| 43         | 110         | 99       |
| 44         | 93          | 92       |
| 45         | 111         | 100      |
| 46         | 94          | 93       |
| 47         | 112         | 101      |
| 48         | 95          | 94       |
| 49         | 113         | 102      |
| 50         | 96          | 95       |
| 51         | 114         | 103      |
| 52         | 97          | 104      |
| 53         | 115         | 105      |
| 54         | 98          | 106      |
| 55         | 116         | 107      |
| 56         | 99          | 108      |
| 57         | 117         | 109      |
| 58         | 100         | 110      |
| 59         | 118         | 111      |
| 60         | 101         | 112      |
| 61         | 119         | 113      |
| 62         | 102         | 114      |
| 63         | 120         | 115      |
| 64         | 103         | 116      |
| 65         | 121         | 117      |
| 66         | 104         | 118      |
| 67         | 122         | 119      |
| 68         | 105         | 120      |
| 69         | 123         | 121      |
| 70         | 106         | 122      |
| 71         | 124         | 123      |
| 72         | 107         | 124      |
| 73         | 125         | 125      |
| 74         | 108         | 126      |
| 75         | 126         | 127      |
| 76         | 109         | 128      |
| 77         | 127         | 129      |
| 78         | 130         | 130      |
| 79         | 131         | 131      |
| 80         | -           | -        |
| Peak       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low        | -           | -        |
| High       | -           | -        |
| Low (Peak)| -           | -        |
| Peak (Low)   \u03e+03 (pLDDT)    \u03e+04     \u03e+05    \u03e+06    \u03e+07    \u03e+08    \u03e+09    \u03e+0A    \u03e+0A    \u03e+0B    \u03e+0B    \u03e+0C    \u03e+0C    \u03e+0D    \u03e+0D    \u03e+0E    \u03e+0E    \u03e+0F    \u03e+0F    \u03e+0F    \u03e+0G    \u03e+0G    \u03e+0H    \u03e+0H    \u03e+0H    \u03e+0I    \u03e+0I    \u03e+0I    \u03e+0J    \u03e+0J    \u03e+0J    \u03e+0J    \u03e+0K    \u03e+0K    \u03e+0K    \u03e+0L    \u03e+0L    \u03e+0L    \u03e+0L    \u03e+0M    \u03e+0M    \u03e+0M    \u03e+0M    \u03e+0N    \u03e+0N    \u03e+0N    \u03e+0N    \u03e+0N    \u03e+0O    \u03e+0O    \u03e+0O    \u03e+0O    \u03e+0O    \u03e+0P    \u03e+0P    \u03e+0P    \u03e+0P    \u03e+0P    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u03e+0Q    \u(Continued)
</details>

![](images/d4def52f1aaa8aa9be90f040ff0e571801ae913d7a2e3a1000e91aa0c782a092.jpg)

<details>
<summary>line</summary>

| AA index | σ(pLDDT) |
| -------- | -------- |
| 0        | 0        |
| 100      | 0        |
| 200      | 0        |
| 300      | 0        |
| 400      | 0        |
| 500      | 0        |
| 600      | 0        |
| 700      | 0        |
</details>

![](images/30e123e4893d412658f4cb54b22f4ba46160c3f5baa2596bb1a8453d3dfffee3.jpg)  
Fig. 2 Initial screening and sequence-based analysis for CPDiffusion-generated artificial KmAgo proteins. a The three steps for the initial screening of the generated 100 sequences (yellow). The excluded sequences at each step are colored in gray, and the final 27 Km-APs are highlighted in red. The filtering thresholds are displayed as dotted horizontal lines. The three panels from top to bottom visualize the protein-wise average pLDDT of generated KmAgo sequences (top), the average volatility of residue-level discrepancies between WT KmAgo and the generated KmAgo sequences (middle), and the count of AA sites with large residue-level pLDDT discrepancies (bottom). b Comparison of residue-wise pLDDT for WT KmAgo and the average Km-APs (upper panel, in red). The standard deviation of the pLDDT difference between WT KmAgo and Km-APs is displayed in the bottom panel. c Summary of the structure (the left two subplots) and sequence variance (the right two subplots) for generated KmAgo sequences. The RMSD values (first subplot) and TM scores (second subplot) of the 27 Km-APs (in red) and 100 generated sequences (in yellow) with respect to WT KmAgo indicate an overall consistency of the AlphaFold2-predicted structures between generated sequences and WT KmAgo, with a few outliers in the group of 100 generated sequences. For the 27 Km-APs, their sequence identity (third subplot) ranges from 50% to 70% compared to WT KmAgo (red) and from 30% to 45% compared to all WT proteins in the NCBI NR database (yellow). Moreover, their pairwise sequence identities (fourth subplot) are below 40% to 80%, with the majority falling near 50%.

# Experimental assessment of artificial proteins on solubility, activity, and thermostability

The previous screening procedure returned 27 Km-APs that exhibit consistent structures with WT KmAgo (Fig. 3a, b) and satisfying diversity at the sequence level. Wet-lab experiments were then proceeded to evaluate the expression, single-strand DNA (ssDNA) cleavage activity, and thermostability of these Km-APs. Protein expression was assessed using a polyG linker fused with green fluorescence protein (GFP) for each Km-AP. Under buffer conditions, all 27 Km-APs displayed notable green fluorescence signals (Fig. 3c), indicating successful expression and solubility. We conducted synchrotron small-angle X-ray

![](images/6389994669bda06215a5b8512d32831799b413acc492ffef6759458f78fbce57.jpg)

<details>
<summary>natural_image</summary>

3D protein structure visualization with colored ribbons and a zoomed-in inset showing labeled residues (D713, D527, E562) without any text or symbols beyond labels.
</details>

b

![](images/3a598694a90286dea5101f4ee9624c60d65a2468ea087e54a24fcd3fb30b62ca.jpg)

<details>
<summary>text_image</summary>

1 118 155 256 333 511 737
N L1 PAZ L2 MID PIWI
</details>

C   
![](images/5b0fbe026e00ac36ddcf34757db4b9d8605e857df67fc36c8101853b27a28492.jpg)

<details>
<summary>text_image</summary>

WT AP1 AP2 AP3 AP4 AP5 AP6 AP7 AP8 AP9 AP10 AP11 AP12 AP13 AP14 AP15 AP16 AP17 AP18 AP19 AP20 AP21 AP22 AP23 AP24 AP25 AP26 AP27
</details>

d   
![](images/3ee59bddb868b303c1556ba5ec5d51a8a72a382e390130f2ddef83a3b0142501.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["Green GNA"] --> B["gDNA binding"]
    B --> C["tDNA binding"]
    C --> D["tDNA cleavage"]
    D --> E["tDNA release"]
```
</details>

e   
![](images/0565421be2ca7c7e2a3d29191513341b1aa176bc98744a4cd7e8c40483389ad0.jpg)

<details>
<summary>bar</summary>

| Sample   | WT   | KmAP (27) |
| -------- | ---- | --------- |
| WT       | 1.0  |           |
| KmAP1    |      | 4.3       |
| KmAP2    |      | 5.0       |
| KmAP3    | 1.3  |           |
| KmAP4    |      | 2.0       |
| KmAP5    |      | 3.7       |
| KmAP6    |      |           |
| KmAP7    |      | 5.2       |
| KmAP8    |      |           |
| KmAP9    | 0.3  |           |
| KmAP10   |      | 4.3       |
| KmAP11   |      |           |
| KmAP12   | 1.4  |           |
| KmAP13   |      | 2.1       |
| KmAP14   |      | 4.1       |
| KmAP15   | 1.1  |           |
| KmAP16   |      | 5.7       |
| KmAP17   | 0.3  |           |
| KmAP18   |      | 3.3       |
| KmAP19   |      |           |
| KmAP20   | 0.0  |           |
| KmAP21   | 1.3  |           |
| KmAP22   |      | 7.2       |
| KmAP23   |      | 8.1       |
| KmAP24   |      | 8.6       |
| KmAP25   |      | 4.8       |
| KmAP26   |      | 7.2       |
| KmAP27   | 0.9  |           |
| KmAP28   |      | 3.2       |
</details>

g   
![](images/58d6974235df33084083ca64c466e17d6d739aebf365fc1f42cfda8f65adfe7a.jpg)

<details>
<summary>bar</summary>

| Category | Percentage (%) |
| :--- | :--- |
| Enhanced Thermostability | 10/27 |
| Enhanced Cleavage Activity | 20/27 |
| Cleavage Activity | 24/27 |
| Expression | 27/27 |
</details>

f   
![](images/b739c2a000c217883eb093aa135c99c669681a7474a12462c5ed276d08f7d855.jpg)

<details>
<summary>bar</summary>

| Strain | WT KmAgo - 2 minutes | Km-AP - 2 minutes | WT KmAgo - 5 minutes | Km-AP - 5 minutes |
|--------|------------------------|---------------------|------------------------|---------------------|
| WT     | 0.4                    | -                   | 0.2                    | -                   |
| Km-AP1 | -                      | 0.3                 | -                      | 0.4                 |
| Km-AP2 | -                      | -                   | -                      | -                   |
| Km-AP3 | -                      | 0.9                 | -                      | 0.4                 |
| Km-AP4 | -                      | 0.2                 | 0.1                    | -                   |
| Km-AP5 | -                      | 0.9                 | -                      | 0.3                 |
| Km-AP6 | -                      | -                   | -                      | -                   |
| Km-AP7 | -                      | 0.2                 | -                      | 0.1                 |
| Km-AP8 | -                      | -                   | -                      | -                   |
| Km-AP9 | -                      | -                   | -                      | -                   |
| Km-AP10| -                      | 0.2                 | -                      | -                   |
| Km-AP11| -                      | 1.1                 | -                      | 0.1                 |
| Km-AP12| -                      | -                   | -                      | -                   |
| Km-AP13| -                      | 0.6                 | -                      | 0.1                 |
| Km-AP14| -                      | 0.7                 | -                      | 0.3                 |
| Km-AP15| -                      | 0.7                 | -                      | 0.3                 |
| Km-AP16| -                      | 0.2                 | -                      | 0.1                 |
| Km-AP17| -                      | 0.1                 | -                      | 0.1                 |
| Km-AP18| -                      | -                   | -                      | 0.1                 |
| Km-AP19| -                      | -                   | -                      | -                   |
| Km-AP20| -                      | 0.5                 | -                      | 0.4                 |
| Km-AP21| -                      | 0.1                 | -                      | -                   |
| Km-AP22| -                      | 0.1                 | -                      | -                   |
| Km-AP23| -                      | 0.4                 | -                      | 0.4                 |
| Km-AP24| -                      | 0.2                 | -                      | 0.3                 |
| Km-AP25| -                      | 0.4                 | -                      | 0.2                 |
| Km-AP26| -                      | 0.6                 | -                      | 0.5                 |
| Km-AP27| -                      | 0.4                 | -                      | 0.1                 |
</details>

Fig. 3 Synthesis and characterization of CPDiffusion-generated artificial KmAgos. a Left panel: representation of the domain architectures of WT KmAgo (predicted by AlphaFold2). The N domain, Linker1, PAZ domain, Linker2, MID domain, and PIWI domain are colored in red, light gray, yellow, green, gray, and blue, respectively. Right panel: catalytic sites of WT KmAgo. b Schematic diagram of the domain organization of WT KmAgo. c 27 Km-APs exhibited soluble expression, visualized by linking GFP to Km-APs. d Schematic diagram of the DNA-catalytic cycle of KmAgo. e Cleavage activity of WT KmAgo and 27 Km-APs at 37 °C on ssDNA. Proteins are loaded with ssDNA guide and then incubated with ssDNA target in a 2:1:1 molar ratio (protein:guide:target). These activities are defined by the slope of the fluorescence intensity vs time curve $^{44}$ . Results from two independent experiments were quantified, with the associated standard deviations represented by error bars. f ssDNA cleavage activities of WT KmAgo and 27 Km-APs after incubation at 42 °C for 2 min and 5 min showing thermostability enhancement of the Km-APs in comparison to WT KmAgo. g Summary of the performance of the 27 tested Km-APs, where all of them can be expressed, with 24 exhibiting single-strand DNA cleavage activity, 20 surpassing the WT's cleavage activity, and 10 showing enhanced thermostability.

scattering (SAXS) to test the status of Km-APs in solution. We calculated the radius of gyration $(R_{g})$ of proteins in buffer using Guinier analysis and the pair distribution function $(P(r))$ . As shown in Supplementary Fig. S50 and Table S14, both analyses demonstrated that the $R_{g}$ of Km-APs is the same as Km-WT, indicating that the Km-APs remain as monomer in buffer. The foldability of Km-APs was investigated by comparing the circular dichroism (CD) signal and SAXS to those of Km-WT, with the results in Supplementary Fig. S51 and Table S14 indicating correct folding in the buffer. Subsequently, we examined the ssDNA cleavage activity of these Km-APs. Figure 3d presents the cleavage process of pAgo proteins, where red fluorescence indicates effective cleavage of the target DNA (tDNA). Remarkably, 24 Km-APs demonstrated ssDNA cleavage activity at 37°C (Fig. 3e; Supplementary Figs. S52 and S58), and 20 Km-APs exhibited enhanced DNA cleavage activity compared to Km-WT. The best-performing protein (Km-AP23) demonstrated nearly 9 times the ssDNA cleavage activity of the WT. We conducted additional experiments to further test the cleavage activity of the Km-APs with significantly enhanced functions. In these two experiments, the ratios of protein:guide:target were set as 5:2:2 and 3:2:2. The results shown in Supplementary Fig. S59 indicated that the Km-APs exhibit enhanced cleavage activity under various protein:guide:target ratios. These results further demonstrated that CPDiffusion can generate Km-APs with enhanced functions. To further validate the enhancement in functionality of Km-AP23, we quantified the biofunction of Km-WT, Km-AP23, and Km-AP9 (reduced function) by using the Michaelis-Menten kinetic model. As shown in Supplementary Fig. S60 and Table S15, we found the $K_{M}$ value for Km-AP23 is decreased and that for Km-AP9 is increased compared with Km-WT, indicating that the affinity of Km-AP23 for substrates is enhanced, while that of Km-AP9 is reduced. Additionally, the $k_{cat}$ value for Km-AP23 is increased and that for Km-AP9 is decreased compared with Km-WT, suggesting that the cleavage efficiency of Km-AP23 is enhanced, while that of Km-AP9 is reduced. These results further demonstrate that Km-AP23 has a higher activity than Km-WT. We also compared Km-AP23 with other well-established WT pAgo proteins (Supplementary Fig. S61) and conducted cleavage assays with different guide DNA (gDNA) and tDNA sequences from various diseases and viruses (Supplementary Fig. S62). Km-AP23 consistently exhibited higher cleavage activity than other mesophilic pAgo proteins across different DNA sequences. To provide more insights into the performance of Km-AP23, we performed electrophoretic mobility shift assay (EMSA) to analyze the binding of Km-AP23 to gDNA. The results, presented in Supplementary Fig. S53, showed that compared with Km-WT, the formation of the protein–gDNA binary complex is increased in the Km-AP23 group at various protein concentrations. This observation demonstrates enhanced gDNA binding by Km-AP23, which can then provide more templates for enhanced binding to tDNA. We also employed the fluorescence polarization assay to study its binding affinity to gDNA and tDNA. The results in Supplementary Fig. S54 showed that the dissociate constant ( $K_{d}$ ) of Km-AP23 is lower than that of WT KmAgo, indicating an increased binding affinity of Km-AP23 to gDNA and tDNA. Furthermore, we tested the nucleic acid preference of Km-AP23 (Supplementary Fig. S63). Km-AP23 displayed enhanced cleavage activity on both DNA and RNA when utilizing ssDNA as a guide. However, it demonstrated either comparable or reduced cleavage activity on DNA and RNA when employing ssRNA as a guide, indicating that Km-AP23 is more likely to use ssDNA as a guide rather than ssRNA $^{32,43}$ . We calculated the binding free energy of gRNA/tDNA for the entire structure of Km-WT and Km-AP23 using molecular dynamics (MD) simulations (the structures of the protein–gRNA–tDNA complex are predicted by AlphaFold3). As shown in Supplementary Fig. S64, the binding free energy of gRNA/tDNA for Km-AP23 is higher than that for Km-WT, which suggests that Km-AP23 may not form a stable protein–gRNA–tDNA structure to perform cleavage. Additionally, we analyzed the distribution of mutation sites in Km-AP23. As shown in Supplementary Fig. S102, the mutations are more frequently located on the protein surface. The thermostability of Km-APs was evaluated by incubating them at 42 °C for 2 min and 5 min, followed by assays for ssDNA cleavage activity, which were then normalized to their respective activities at 37 °C. Fig. 3f shows that 10 of 27 Km-APs exhibited greater thermostability than WT KmAgo. Particularly noteworthy were some Km-APs, such as Km-AP5 and Km-AP14 (Fig. 3f), which showed concurrent enhancements in both activity and thermostability.

For Pf-APs, we selected 15 Pf-APs for wet experiment validation. Although the structures of KmAgo and PfAgo are considerably conservative (Fig. 4a, b), with a sequence identity of 25.42%, the two proteins diverge at different evolutionary branches (Fig. 5a), and they have distinct active temperatures and nucleic acid preferences $^{32,33,44}$ . The SDS-PAGE and SAXS experiments demonstrated that all Pf-APs can be purified and remain as monomers in the buffer, respectively (Supplementary Fig. S90 and Table S24). The overall packing of Pf-APs was investigated by comparing the SAXS to that of Pf-WT; and the result in Supplementary Fig. S91 indicated correct folding in the buffer. The ssDNA cleavage assay was performed on these Pf-APs, and remarkably, all 15 Pf-APs demonstrated ssDNA cleavage activity (Fig. 4c; Supplementary Figs. S93 and S94). To comprehensively assess their performance, we used PfAgo's ssDNA cleavage activities at both 45 °C and 95 °C, and KmAgo's ssDNA cleavage activities at 45 °C as references. All Pf-APs exhibited enhanced cleavage activity compared to WT PfAgo at 45 °C. Furthermore, 11 Pf-APs showed enhanced cleavage activity compared to WT KmAgo at 45 °C, and 6 Pf-APs (at 45 °C) were even more active than WT PfAgo at 95 °C (Fig. 4e). A notable observation is that the melting temperature ( $\sim$ 50 °C) of Pf-APs is lower compared to WT PfAgo ( $\sim$ 100 °C) (Fig. 4d), and the activity of Pf-APs is enhanced at moderate temperatures. These results can be attributed to the fact that our training dataset primarily consists of pAgo proteins from mesophilic prokaryotes (Supplementary Fig. S101). Thus, we can conclude that Pf-APs generated by CPDiffusion maintain the functional feature from the template WT, while their thermostability, associated with the overall AA packing, is inherited from the training dataset. This example might pave a new route for future applications to engineer a hyperthermophilic protein to work at the mesophilic condition.

Overall, the enhanced biofunctions observed in the tested Km-APs and Pf-APs, especially in terms of DNA cleavage activity, highlight the promising ability of CPDiffusion in function-oriented protein design. The model efficiently and effectively learns, discovers, and explores the implicit 'sequence-structure-function' relationship from a high-quality training dataset comprising a small set of proteins from the same family. This capability leads to the reliable generation of protein sequences with the desired functionality and enhanced performance.

# Bioinformatical and computational analysis of CPDiffusion-generated novel sequences

To understand the functional and evolutionary relationships between the CPDiffusion-generated sequences and the WT pAgo proteins in terms of their function and evolution relationship, we performed a comprehensive analysis of their sequences and structures. First, we performed an evolutionary analysis on the Km-APs and Pf-APs to determine their relationship with other WT pAgo proteins. A phylogenetic tree was constructed through multiple sequence alignment (MSA) of Km-APs, Pf-APs, and proteins in the pAgo database (Fig. 5a and Materials and methods section). The designed Km-APs and Pf-APs, positioned within the long-A clade, belong to the KmAgo lineage and the PfAgo lineage, respectively, and share evolutionary properties with long-A pAgo proteins. We then delve into the conservative patterns captured by CPDiffusion-generated sequences at the 33 align-based conservative AA sites. For both KmAgo (Fig. 5b) and PfAgo (Supplementary Fig. S96), the generated sequences closely mirror the distribution of conserved AAs in the dataset. Additionally, the catalytic motifs DEDD (for KmAgo, in Fig. 5c and Supplementary Fig. S97) and DEDH (for PfAgo, in Supplementary Fig. S98) are preserved perfectly in the generated sequences, the correct generation of which is pivotal for the catalytic functions of pAgo proteins $^{45}$ . We attribute the success of automatically capturing these crucial residues to the abundance of the high-quality pAgo dataset used to train the model. As supporting evidence, the generated sequences failed to retain both the DEDX motif and the conservative sites necessary for recovering desired groups of AAs when the model was trained without pAgo proteins (bottom panels in Fig. 5b, c). Furthermore, the surface electrostatic properties of Km-APs and Pf-APs exhibit resemblances to those of the WT KmAgo and PfAgo, respectively, including the negatively charged core for metal ion binding at the cleavage site and the positively charged surface responsible for target nucleic acid binding (Fig. 5d; Supplementary Figs. S43 and S85). These findings affirm CPDiffusion's ability to assimilate intrinsic sequential and structural characteristics, thereby ensuring the functional efficacy of the resultant proteins.

![](images/07aa6f1879435d54f7450b5a787e4a7e136e28e58a1022af088e21aa74c1db5c.jpg)

<details>
<summary>natural_image</summary>

3D protein structure visualization with colored ribbons and a magnified inset showing labeled residues (no text or symbols on the diagram itself)
</details>

b

![](images/896ef5c94cfafe51a181008c090e5022b7209cdccd7dd07f119a02095d845d3c.jpg)

<details>
<summary>text_image</summary>

1 109 152 276 362 545 771
N L1 PAZ L2 MID PIWI
</details>

![](images/4785d60d6d2832029c5f3a2fb99ca079a6144d5f29e9eea083d12a85ff796abf.jpg)

<details>
<summary>bar</summary>

| Genotype | WT Pf/KmAgo | PF-AP (45 °C) |
|---|---|---|
| KpnAgg-45 | 1.0/0.2 | |
| PflAgg-45 | | |
| PflAgg-95 | 5.8/1.0 | 7.8/1.3 |
| PF-AP1 | | 1.9/0.3 |
| PF-AP2 | | 11.2/1.9 |
| PF-AP3 | | 2.7/0.5 |
| PF-AP4 | | 10.0/1.7 |
| PF-AP5 | | 2.5/0.4 |
| PF-AP6 | | 0.4/0.1 |
| PF-AP7 | | 0.3/0.0 |
| PF-AP8 | | 6.2/1.1 |
| PF-AP9 | | 0.6/0.1 |
| PF-AP10 | | 3.2/0.6 |
| PF-AP11 | | 0.3/0.1 |
| PF-AP12 | | 10.0/1.7 |
| PF-AP13 | | 3.0/0.5 |
| PF-AP14 | | 8.1/1.4 |
The chart displays the relative DNA cleavage activity for two genotypes: WT Pf/KmAgo and PF-AP (45 °C). The values in the table represent the normalized ratio of cleavage activity for each genotype under both conditions.
</details>

![](images/ba8233d9c860b4cbfd43b166fc43ee9e50606292c9f872e5647af963527b7f07.jpg)

<details>
<summary>bar</summary>

| Catalyst | Tm (°C) |
| :--- | :--- |
| Pt-Ago | 100.0 |
| Pt-AP1 | 59.3 |
| Pt-AP2 | 53.7 |
| Pt-AP3 | 53.1 |
| Pt-AP4 | 54.0 |
| Pt-AP5 | 54.5 |
| Pt-AP6 | 52.7 |
| Pt-AP7 | 53.6 |
| Pt-AP8 | 53.1 |
| Pt-AP9 | 53.4 |
| Pf-AP10 | 57.8 |
| Pf-AP11 | 54.5 |
| Pf-AP12 | 52.7 |
| Pf-AP13 | 53.2 |
| Pf-AP14 | 53.2 |
| Pf-AP15 | 54.3 |
</details>

e   
![](images/4956bd69a46464e986d5b5fae9e5184f5b1a2e52ed8534a74cf9fd3632f6ac48.jpg)

<details>
<summary>bar</summary>

| Category | Percentage (%) |
|---|---|
| Expression | 15/15 |
| Cleavage Activity | 15/15 |
| Enhanced Cleavage Activity (over PfAgo - 45°C) | 15/15 |
| Enhanced Cleavage Activity (over KmAgo - 45°C) | 11/15 |
| Enhanced Cleavage Activity (over PfAgo - 95°C) | 6/15 |
</details>

Fig. 4 Synthesis and characterization of CPDiffusion-generated artificial PfAgos. a Left panel: representation of the domain architectures of WT PfAgo (predicted by AlphaFold2). The N domain, Linker1, PAZ domain, Linker2, MID domain, and PIWI domain are colored in red, light gray, yellow, green, gray, and blue, respectively. Right panel: catalytic sites of WT PfAgo. b Schematic diagram of the domain organization of WT PfAgo. c Cleavage activities of 15 Pf-APs at 45 °C. Proteins are loaded with ssDNA guide and then incubated with ssDNA target in a 2:1:1 molar ratio (protein:guide:target). The activities are defined by the slope of the fluorescence intensity vs time curve $^{44,52}$ . Results from two independent experiments were quantified, with the associated standard deviations represented by error bars. d Melting temperature (Tm) of WT PfAgo and Pf-APs. Tm of Pf-APs is determined by DSF spectra, and Tm of WT PfAgo is retrieved from $^{44}$ . e Out of the 15 tested Pf-APs, all of them can be expressed, exhibiting ssDNA cleavage activity, and surpassing the WT PfAgo's cleavage activity at 45 °C. Additionally, 6 Pf-APs surpass the WT PfAgo's cleavage activity at 95 °C, and 11 Pf-APs exceed the WT KmAgo's cleavage activity at 45 °C.

The observation of discernible variations in protein enzymatic activity, despite the overall similarity in APs' structure to the WT's, suggests the presence of distinct inter-residue interactions within the APs. To explore this, we selected six Km-APs (Km-AP8, Km-AP9, and Km-AP19 with reduced cleavage activity; Km-AP22, Km-AP23, and Km-AP27 with enhanced cleavage activity) and analyzed the impact of interactions in catalytic sites on the alteration in cleavage activity. The catalytic tetrad (D527, E562, D596, and D713) of the KmAgo protein forms a specific conformation to cleave the tDNA $^{38,45}$ . In the case of Km-AP8, the E562 in the loop region of KmAgo forms a small alpha-helix (highlighted in red in Supplementary Fig. S65), and this structural change might hinder E562 from inserting into the catalytic pocket due to increased steric hindrance. Regarding Km-AP9 and Km-AP19, there are missing beta-sheets near D527 (highlighted in orange and green in Supplementary Fig. S65), leading to a reduction in electrostatic interactions (Supplementary Table S18) and potentially destabilizing the structure of the catalytic pocket. Conversely, in the case of Km-AP22, Km-AP23, and Km-AP27, which exhibit higher activity than Km-WT, certain AAs within the

![](images/23423c6b9c63bdfb811a8e8ec2a1d27dd7084f1ec0aba04b7feef67cfeaf2789.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["short"] --> B["WT PfAgo"]
    A --> C["Pf-AP1 ~ Pf-AP15"]
    A --> D["Km-AP1 ~ Km-AP27"]
    A --> E["WT KmAgo"]
    F["long-B"] --> G["short"]
    F --> H["long-A"]
    F --> I["short"]
    style A fill:#d4edda,stroke:#333
    style F fill:#e6f7ff,stroke:#333
    style G fill:#fff,stroke:#333
    style H fill:#fff,stroke:#333
    style I fill:#fff,stroke:#333
    style_J["short"] fill:#d4edda,stroke:#333
    style_K["long-B"] fill:#d4edda,stroke:#333
    style_L["short"] fill:#d4edda,stroke:#333
    style_M["long-A"] fill:#d4edda,stroke:#333
    style_N["short"] fill:#d4edda,stroke:#333
    style_O["long-B"] fill:#d4edda,stroke:#333
    style_P["short"] fill:#d4edda,stroke:#333
    style_Q["long-A"] fill:#d4edda,stroke:#333
    style_R["short"] fill:#d4edda,stroke:#333
    style_S["long-B"] fill:#d4edda,stroke:#333
    style_T["short"] fill:#d4edda,stroke:#333
    style_U["long-A"] fill:#d4edda,stroke:#333
    style_V["short"] fill:#d4edda,stroke:#333
    style_W["long-B"] fill:#d4edda,stroke:#333
    style_X["short"] fill:#d4edda,stroke:#333
    style_Y["long-A"] fill:#d4edda,stroke:#333
    style_Z["short"] fill:#d4edda,stroke:#333
    style_AA["long-B"] fill:#d4edda,stroke:#333
    style_AB["short"] fill:#d4edda,stroke:#333
    style_AC["long-A"] fill:#d4edda,stroke:#333
    style_AD["short"] fill:#d4edda,stroke:#333
    style_AE["long-B"] fill:#d4edda,stroke:#333
    style_AF["short"] fill:#d4edda,stroke:#333
    style_AG["long-A"] fill:#d4edda,stroke:#333
    style_AH["short"] fill:#d4edda,stroke:#333
    style_AI["long-B"] fill:#d4edda,stroke:#333
    style_AJ["short"] fill:#d4edda,stroke:#333
    style_AK["long-A"] fill:#d4edda,stroke:#333
    style_AL["short"] fill:#d4edda,stroke:#333
    style_AM["long-B"] fill:#d4edda,stroke:#333
    style_AN["short"] fill:#d4edda,stroke:#333
    style_AO["long-A"] fill:#d4edda,stroke:#333
```
</details>

![](images/bff669d7a83b1e86b573eb029c2b3ce3804b9e89b2953c071a2d74828335c860.jpg)

<details>
<summary>bar</summary>

| Mutation | Model | N | bits |
| --- | --- | --- | --- |
| WT pAgo | L2 | 315 | 3 |
| WT pAgo | L2 | 317 | 3 |
| WT pAgo | L2 | 319 | 3 |
| WT pAgo | L2 | 330 | 3 |
| WT pAgo | L2 | 334 | 3 |
| WT pAgo | L2 | 438 | 3 |
| WT pAgo | L2 | 450 | 3 |
| WT pAgo | L2 | 504 | 3 |
| WT pAgo | L2 | 506 | 3 |
| WT pAgo | L2 | 511 | 3 |
| WT pAgo | L2 | 512 | 3 |
| WT pAgo | L2 | 514 | 3 |
| WT pAgo | L2 | 525 | 3 |
| WT pAgo | L2 | 526 | 3 |
| WT pAgo | L2 | 543 | 3 |
| WT pAgo | L2 | 547 | 3 |
| WT pAgo | L2 | 594 | 3 |
| WT pAgo | L2 | 602 | 3 |
| WT pAgo | L2 | 620 | 3 |
| WT pAgo | L2 | 622 | 3 |
| WT pAgo | L2 | 645 | 3 |
| WT pAgo | L2 | 656 | 3 |
| WT pAgo | L2 | 660 | 3 |
| WT pAgo | L2 | 668 | 3 |
| WT pAgo | L2 | 670 | 3 |
| WT pAgo | L2 | 671 | 3 |
| WT pAgo | L2 | 673 | 3 |
| WT pAgo | L2 | 692 | 3 |
| WT pAgo | L2 | 693 | 3 |
| WT pAgo | L2 | 706 | 3 |
| WT pAgo | L2 | 708 | 3 |
| WT pAgo | L2 | 712 | 3 |
| WT pAgo | L2 | 736 | 3 |
| 27 Km-APs (model trained with 694 WT pAgo) - L2: PLFLGLGKQYKPWLGLGFEGHEVYGCLGPPLLLTPTAF; MID: PLFLGLGKQYKPWLGLGFEGHEVYGCLGPPLLLTPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILLSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILLSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILLSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILLSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILNAPILSPTAF; MID: PLFLGLGKQYKPWLGLGFGEHGDLVGLNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GLNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GrNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNLAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GrNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; MID: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF;Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Mid: PLFLGLGKQYKPWL GLFGEHGDLV GlNAPILSPTAF; Medium ID (L2): PVFyKKQyKPWLGLGFGEHGDLV GLVLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPRLPMLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRMLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRPLRMLRPLRPLRPLRPLRPLRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLRRRLARRLRRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRSRTTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRTRNR R F R F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F F<fcel>WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
WT pAgo
</details>

![](images/759c15daa96df1e0953ef382ba1f1939eac8038573f54fdca9ea6302ff41ab6f.jpg)

![](images/eb242153d9d79aa077c777f8496ea8aa3cddd94502ca83ae41d5d8dccf70ed38.jpg)

<details>
<summary>text_image</summary>

d
Nucleic Acids Binding Sites
WT KmAgo
Metal Ions Binding Sites
Km-AP23
</details>

![](images/d3869a5c2bc6e3cb27143a4f929b696ae12d537c4700589b135a81e29c71113a.jpg)

<details>
<summary>scatter</summary>

| Category             | Count |
| -------------------- | ----- |
| Km-AP                | 27    |
| Generated KmAgo      | 100   |
| WT pAgo protein      | 694   |
| WT KmAgo            | 1     |
</details>

turn fold into beta-sheets (highlighted in green in Supplementary Fig. S66). This observation suggests the presence of more hydrogen bonds and salt bridges compared to the WT (Supplementary Table S18). Together, the increased interactions around the catalytic sites could enhance the structural stability of the catalytic pockets.   
We further calculated the binding free energy of gDNA/tDNA in the catalytic pockets of Km-WT, Km-AP23 (enhanced function) and Km-AP9 (reduced function) using MD simulation (the structures of the protein–gDNA–tDNA complexes are generated using AlphaFold3). As shown in Supplementary Fig. S67, the binding free energy of gDNA/tDNA in the catalytic pocket of Km-

Fig. 5 Evolutionary analysis on CPDiffusion-generated pAgo proteins. a Phylogenetic tree of natural pAgo protein sequences and generated Km-APs and Pf-APs. b Conservative patterns of WT pAgo (upper panel), Km-APs (middle panel), and KmAgo sequences generated by CPDiffusion trained without the pAgo dataset (lower panel). The conservative positions are presented based on the alignment of the pAgo dataset. c AA composition at the catalytic motif (DEDD) of Km-APs (upper panel) and KmAgo sequences generated by CPDiffusion trained without the pAgo dataset (lower panel, details in Supplementary Fig. S100). Each pie chart denotes the AA composition of the generated protein sequences at the site specified below the pie chart, and the top AA types with >5% occurrence are listed above the pie chart. Training with the pAgo dataset significantly improves the model performance in preserving the conservative patterns for KmAgo. d Electrostatic surface of MID domain and PIWI domain in Km-WT and Km-AP23. Color ranges from red for negative potential through white to blue for positive potential. The arrows indicate the nucleic acid-binding sites and metal ion-binding sites. e Computational analysis of WT pAgo and generated KmAgos with t-distributed stochastic neighbor embedding (t-SNE). Each point represents a protein sequence embedding in a two-dimensional space for visualization purposes. The Km-APs generated by CPDiffusion tend to move from Km-WT toward the entire landscape of WT pAgo proteins.

AP23 is lower than that in Km-WT, while in Km-AP9 it is higher. This suggests that the binding affinity of gDNA/tDNA in the catalytic pocket of Km-AP23 is higher, whereas that in Km-AP9 is lower compared to Km-WT. This stable binding state might facilitate tDNA cleavage, because the conformation of the catalytic pocket is crucial for the catalytic motif to cleave the tDNA $^{38,45}$ .

# DISCUSSION

This study introduces CPDiffusion, a novel pipeline for generating functional sequences tailored to a given protein backbone. We showcased the remarkable potential of this generative pipeline through its application to generate mesophilic endonucleases based on WT KmAgo and PfAgo with enhanced functionality. The generated novel sequences of KmAgo and PfAgo are <70% similar to their WT template sequences. For both groups of designed pAgo proteins, more than 90% novel sequences acquired DNA cleavage activity with over 70% exhibited activity enhancement over their WT baselines. Notably, the best-performing novel KmAgo achieves nine times better activity than WT KmAgo. The best novel PfAgo shifts the melting temperature of WT PfAgo from approximately 100 °C to 50 °C, and its ssDNA cleavage activity at 45 °C is two times that of WT PfAgo at 95 °C, which is 11 times that of WT KmAgo at moderate temperatures. These remarkable results demonstrate CPDiffusion's strong potential in automatically learning from WT functional proteins and designing valid protein sequences with highly complex biofunctions toward enhanced functions.

Additionally, APs with enhanced functions could be potentially applied in in vivo biotechnology $^{25}$ , particularly for cellular-level nucleic acid labeling. Their high substrate affinity, stability within protein–substrate complexes, and precise targeting offer substantial advantages over conventional nucleic acid-binding methods like DNA-painting and fluorescence in situ hybridization (FISH) $^{27,46}$ . For instance, APs could assist gDNA in binding to nucleic acids within mammalian cells (such as HEK293T cells, HeLa cells, and fly embryos). The gDNA carries overhang initiator sequences to initiate hybridization chain reactions, whereby multiple fluorophore-tagged secondary probes are recruited and assembled into a chain to amplify the signal. Compared to traditional FISH, pAgo-based FISH could stain nucleic acids within cells effectively and accurately at moderate temperatures without formamide treatment, which is known to be toxic and a potential teratogen. Additionally, the high cleavage activity of APs could be leveraged for the specific cutting of labeled nucleic acids in cells, preparing the way for multiple rounds of nucleic acid labeling. Furthermore, the joint action of pAgo with enhanced function and nuclease-deficient RecBC helicase holds the potential to cleave double-stranded DNA $^{29}$ , potentially leading to gene therapy approaches that precisely target genes responsible for diseases. Thus, the applications of APs could open up novel opportunities for developing therapies, in vivo imaging, cancer immunotherapy, and gene editing.

There has been considerable progress in designing new functional proteins using deep learning methods with experimental validations. ProteinGAN $^{6}$ learns the evolutionary relationships of protein sequences directly from the sophisticated multidimensional space of AA sequences. Out of 55 artificial sequences generated by ProteinGAN that contain 321 AAs and one functional domain, 24% of the new proteins are soluble and display malate dehydrogenase catalytic activity. Pre-trained ProGen $^{8}$ , a large language model trained on 280 million protein sequences and billions of network parameters, allows for conditional protein design. Through fine-tuning the model on a particular protein family, it generates lysozyme sequences ( $\sim$ 120 AAs) with low sequence identities, and thousands of protein samples exhibit activity. Lately, Watson et al. $^{9}$ introduced RFdiffusion, a function-oriented protein design method based on structures. This method demonstrates outstanding performance in protein monomer design, protein binder design, symmetric oligomer design, enzyme active site scaffolding, and symmetric motif scaffolding. In comparison, CPDiffusion establishes a discrete denoising diffusion model for protein sequence generation characterized by protein-specific conditions, such as template secondary and tertiary structure, and extremely conserved AAs. Taking advantage of these specifications on the studied protein, valid sequences could be generated automatically by CPDiffusion with 4 million parameters trained on $\sim$ 20,000 family-diverse and 700 family-specific WT proteins. The model comprehends proteins' intrinsic sequence-structure-function construction rules to guide sequence generation even for excessively long protein sequences ( $\sim$ 800 AAs) and those with highly complex functionality (six functional domains). CPDiffusion effectively learns the conservative patterns and other construction rules from the trained pAgo protein family. Remarkably, the pAgo sequences generated by CPDiffusion disperse from the template WT protein towards the landscape of the pAgo proteins family, encompassing diverse AA combinations and enzymatic mechanisms. Despite significant sequence differences, the proteins generated by CPDiffusion show high similarity to natural proteins in the high-dimensional space. In other words, our method acquires knowledge of protein sequences, structures, and functionality in nature, facilitating exploration in latent space to unveil novel protein sequences with desired properties, such as thermostability, affinity ( $K_{M}$ ) and catalytic efficiency ( $k_{cat}$ ) to substrate, and overall activity ( $k_{cat}/K_{M}$ ). In contrast to rational design or directed evolution, our deep learning-based protein generation strategy fosters a more extensive realm for exploring protein sequences, all while preserving functional integrity. Moreover, since our method exhibits a high success rate (>90%) in generating diverse protein sequences (altering up to 400 AAs in a single step) with enzymatic activity, it offers a new avenue for protein engineering and the potential expansion of the sequence library and protein fitness landscape, providing researchers with a broader range of options to explore for desired protein functions within the family.

CPDiffusion is dedicated to generating novel AA sequences that exhibit low sequence homology with WT proteins, while demonstrating significantly improved enzymatic activity that better aligns with certain application requirements. While WT proteins, after hundreds of millions of years of natural evolution in distinct physiological conditions, may exhibit similar enzymatic functions with largely different sequences, the likelihood of failure is high when attempting to manually simulate this evolutionary process. CPDiffusion learns from a small set of training datasets, enabling the alteration of hundreds of AAs in a single step to design novel multi-domain sequences. Remarkably, CPDiffusion achieves a success rate of over 90% and successfully discovers highly active sequences that have not been reported in the literature. The underlying generation strategy also plays a pivotal role in expanding the available reservoir of potential protein candidates, thereby establishing a paradigm shift in the exploration of existing proteins. Additionally, our end-to-end generation method facilitates protein engineering endeavors. When engineering a protein toward desired functionalities, our method does not require time-consuming iterative selections like directed evolution methods, which start from single-site mutations and gradually combine multiple mutations through lengthy iterative processes. Meanwhile, the progressive denoising steps integrated within our CPDiffusion can be perceived as guided pathways leading from arbitrary initial sequences toward their optimized states in a latent space. Our model streamlines the generation and evolution process by enabling the direct creation of proteins that manifest commendable biological performance in a single step. This approach, in turn, presents a myriad of innovative starting points that propel directed evolution toward the swift discovery of novel sequences possessing superior properties. The efficiency and efficacy exhibited by CPDiffusion suggest promising prospects for expediting the protein design and discovery.

# MATERIALS AND METHODS

# Conditional protein denoising diffusion

DDPMs $^{11}$ approximate a distribution by parameterizing the reversal of a discrete-time forward diffusion process. In the context of protein sequence generation, the forward diffusion operates on the distribution of AA types $X_{0}^{aa}$ that involves the iterative noise addition for T steps until reaching $q(X_{T}^{\mathrm{aa}})$ , a distribution indistinguishable from a reference independent transition distribution. The forward diffusion ( $X_{0}^{aa} \rightarrow X_{T}^{aa}$ ) samples $X_{t}^{aa}$ at every step t ( $t = 1, \ldots, T$ ) using the forward diffusion kernel defined as $q(X_{t}^{\mathrm{aa}}|X_{t-1}^{\mathrm{aa}}) = X_{t-1}^{\mathrm{aa}}|IQ_{t}$ until $X_{T}^{\mathrm{aa}} \sim q(X_{T}^{\mathrm{aa}})$ , where $Q_{t}$ denotes the transition probabilities at t. The reverse diffusion ( $X_{T}^{aa} \rightarrow X_{0}^{aa}$ ) samples $X_{T}^{aa} \sim p_{\theta}(X_{T}^{aa}) \approx q(X_{T}^{aa})$ to convert from the prior into samples of the learned data distribution, i.e., $X_{0}^{aa} \sim p_{\theta}(X_{0}^{aa})$ . During the progressive training process, the generative probability distribution $p_{\theta}(X_{t-1}^{\mathrm{aa}}|X_{t}^{\mathrm{aa}})$ is parameterized by a neural network $f(\theta)$ that embeds additional characterization of protein instances, such as their topology and physicochemical features. We represent proteins as graphs with nodes corresponding to AAs and implement equivariant graph neural networks (e.g., EGNN $^{47}$ ) that perform rotation and translation equivariance on aggregating node attributes based on relative spatial relationships of corresponding neighboring AAs. Additional conditions are also possible to be inserted to guide the denoising process, such as the secondary structure and transition matrix. Notably, we defined a conserved AA as the known region and conditioned the reverse diffusion process of an unconditional DDPM for sequence inpainting $^{14}$ . We fixed D713 for the WT KmAgo $^{32,43}$ , which is the position of the catalytic site that depends on the particular Ago of interest. The weights in the neural network $f(\theta)$ are optimized by minimizing the cross-entropy $\mathcal{L}_{CE}$ between $\hat{p}_{\theta}(X^{\mathrm{aa}})$ , the network prediction that approximates $p_{\theta}(X^{\mathrm{aa}})$ , and the observed AA types. Further details regarding the diffusion model can be found in Supplementary information.

# Structure prediction and comparison

To predict the structure for the artificial Ago sequences generated by conditional protein denoising diffusion, we used AlphaFold2 in singlesequence mode with MSA and with PDB templates. The highest-ranked predicted structure among the five models was used. The RMSD values between WT and artificial Ago proteins in our study were calculated using PyMOL (The PyMOL Molecular Graphics System, Version 2.0, Schrödinger, LLC.). Hydrogen bonds are defined as polar contacts in proteins; salt bridges are characterized by identifying oxygen atoms in AAs and nitrogen atoms in basic AA pairs that are within a distance of 4 Å.

# pAgo protein database

We constructed a dataset containing 694 pAgo proteins, selected from a comprehensive Ago dataset $^{37}$ . This curated set represents a broad diversity of pAgo types, including short, long-A, and long-B pAgo proteins. We performed all five models that AlphaFold2 $^{39}$ provides to predict the structures of WT pAgo sequences. Since the results derived from five different models are generally consistent, we used the results of all proteins via Model 1 for further analysis. In Supplementary Figs. S100 and S101, we delved into the diversity of the pAgo database to alleviate concerns regarding data bias and highlighted its crucial role in enhancing the performance of CPDiffusion. Generally, pAgo proteins in the dataset exhibit structural conservation alongside sequence diversity. Furthermore, the majority of WT proteins are mesophilic pAgos, with a few long-A pAgo proteins belonging to the thermophilic category.

# Sequence and structure analysis

The model-generated Ago proteins and 694 Ago proteins from the database were subjected to MSA using the MUSCLE v5 software with the super5 algorithm $^{48}$ . Conservation scores for each residue were computed by

$$
R _ {\text { seq }} = \log_ {2} N - \left(- \sum_ {n = 1} ^ {N} p _ {n} \log_ {2} p _ {n}\right),
$$

where $p_{n}$ is the observed frequency of AA n, and N = 20 for all 20 kinds of AAs. Conservation score equals $R_{seq}$ multiplied by the fraction of non-gapped positions in the column to apply the gap penalty. Residues in the Ago database scoring above 2.5 were selected. Residues in the design scoring below 0.2 were excluded to mitigate alignment discrepancies (Supplementary Fig. S99). The conserved residues were visualized using WebLogo $^{49}$ . The phylogenetic tree was computed via IQ-TREE v1.6 with 1500 ultrafast bootstraps and BLOSUM62 was used as a substitution model $^{50}$ . FigTree v1.4.4 was used to visualize the phylogenetic tree (http://tree.bio.ed.ac.uk/software/figtree/). The electrostatic surface, or the Coulombic electrostatic potential of the protein was subsequently assessed using the 'coulombic' command in Chimera visualization tool, which provided a graphical display of the distribution of electrostatic potential on the surface of the protein.

# Protein expression and purification in BL21(DE3)

A codon-optimized version of KmAgo, Km-APs, PfAgo, Pf-APs, BI Ago, PbAgo, CbAgo, and SeAgo genes were synthesized by Sangon Biotech (Shanghai, China). They were cloned into the pET15(b) plasmid (the construction of Ago protein is shown in Supplementary Figs. S48 and S49) to construct pEX-Ago with an N-terminal His-tag. The expression plasmids were transformed into Escherichia coli BL21(DE3) cells. A 30 mL seed culture was grown at 37 °C in LB medium with 50 μg/mL kanamycin and was subsequently transferred to 500 mL of LB in a shaker flask containing 50 μg/mL kanamycin. The cultures were incubated at 37 °C until the OD600 reached 0.6–0.8, and protein expression was then induced by the addition of isopropyl-D-thiogalactopyranoside (IPTG) to a final concentration of 0.5 mM, followed by incubation for 16–20 h at 18 °C. Cells were harvested by centrifugation for 30 min at 4000 rpm, and the cell pellets were collected for later purification. The cell pellets were resuspended in lysis buffer (25 mM Tris-HCl, 500 mM NaCl, 10 mM imidazole, pH 7.4) and then disrupted using a High-Pressure Homogenizer at 700–800 bar for 5 min (Gefran, Italy). The lysates were centrifuged for 30 min at 12,000 rpm at 4 °C, after which the supernatants were subjected to Ni-NTA affinity purification with elution buffer (25 mM Tris-HCl, 500 mM NaCl, 250 mM imidazole, pH 7.4). Further gel filtration purification using a Superdex 200 (GE Tech, USA) was carried out with an elution buffer. The fractions resulting from gel filtration were analyzed by SDS-PAGE. The fractions fractions containing the protein were flash frozen at −80 °C in buffer (15 mM Tris-HCl, pH 7.4, 200 mM NaCl, 10% glycerol).

# ssDNA/RNA cleavage assay

For standard activity assays of WT and APs, cleavage experiments were performed in a 2:1:1, 5:2:2, or 3:2:2 molar ratio (protein:guide:target). For studying the effect of temperature on the activity of proteins, they were incubated at 42 °C for 2 min and 5 min before conducting the ssDNA cleavage assay. First, 5 μM protein was mixed with a synthetic 1 μM gDNA guide in the reaction buffer (15 mM Tris-HCl (pH 7.4), 200 mM NaCl, and 5 mM MnCl₂). The solution was then pre-incubated at 37 °C for 20 min. After pre-incubation, 1 μM tDNA, which was labeled with the fluorescent group 6-FAM at the 5'-end and the quencher BHQ1 at the 3'-end, was added to the mixture. The fluorescence signals were traced by the quantitative real-time PCR QuantStudio 5 (Thermo Fisher Scientific, USA) with $\lambda_{ex} = 495$ nm and $\lambda_{em} = 520$ nm. The results were analyzed by QuantStudioTM Design & Analysis Software v1.5.1. The guide and target nucleic acids used for cleavage are listed in Supplementary Tables S16 and S17. Two independent experiments were conducted to determine the cleavage activity of Ago proteins. The original data were shown in Supplementary Figs. S55–S59 and S92. For the kinetic measurements, the parameters $k_{cat}$ and $K_M$ were determined by fitting the Michaelis-Menten equation to the velocity of each reaction as a function of the concentration of ssDNA target.

# CD spectroscopy

The CD measurements on the secondary structure of Km-WT and Km-APs were performed in the Jasco J-1500 spectropolarimeter with a 1 mm pathlength cell. The concentrations of proteins were 0.1 mg/mL in 1× PBS buffer (pH = 7.4). For CD spectra, PBS buffer was used as the solvent instead of Tris-HCl buffer because the Tris-HCl buffer has a strong CD background, which would significantly affect the analysis of the CD signal of proteins $^{44}$ . The original data are shown in Supplementary Fig. S51.

# Fluorescence polarization assay

To determine the apparent $K_{d}$ for proteins binding to either gDNA or tDNA, a fluorescence polarization assay was conducted using a multifunctional enzyme-linked immunosorbent assay plate reader (Spark, Tecan). The solution was prepared by combining 5 nM of 3' 6-FAM-labeled gDNA or tDNA with proteins across a concentration range of 0 to 1500 nM in a reaction buffer (15 mM Tris-HCl, pH 7.4, 200 mM NaCl, and 5 mM $MnCl_{2}$ ). This mixture was incubated at 37 °C for 1 h and subsequently transferred to a light-protected 96-well ELISA plate. The degree of polarization was measured using the Spark Tecan plate reader, employing an excitation wavelength of 485 nm and an emission wavelength of 525 nm. All experiments were independently conducted three times. The binding percentages were analyzed using Microsoft Excel and Prism 8 (GraphPad) software. The data were fitted with the Hill equation, incorporating a Hill coefficient of 2 to 2.5. The original data are shown in Supplementary Fig. S54.

# Cell-free protein expression and extraction

The expression of Km-WT and Km-APs was accomplished utilizing the Tierra Bioscience cell-free expression platform. The preparation of cell-free extracts for protein expression was conducted in adherence to the methodology established by Sun et al. $^{51}$ .

# Differential scanning fluorimetry

Each protein sample (PfAgo and Pf-APs) containing 1 $\mu$ M of protein in a buffer containing 15 mM Tris-HCl (pH = 7.4) and 200 mM NaCl was prepared in triplicate and added to PCR tubes. SYPRO Orange dye available as 5000× stock (Sigma-Aldrich) was added just before the measurement of proteins in an appropriate amount to achieve a final concentration of the dye of 5×. The thermal denaturation of proteins was monitored by exciting the SYPRO Orange dye at 470 nm and monitoring its fluorescence emission at 570 nm using Q-PCR (Analytikjena, Germany). The baseline correction is used by the Opticon Monitor software available on the PCR instrument. The original data are shown in Supplementary Fig. S95.

# SAXS

SAXS measurement was employed to analyze the status of proteins in the buffer. Synchrotron SAXS measurements were conducted at BL19U2 beamline in Shanghai Synchrotron Radiation Facility. The X-ray wavelength was 0.103 nm. Protein samples were dissolved in a buffer containing 15 mM Tris-HCl (pH 7.4), 200 mM NaCl. The concentration of samples is 0.5 mg/mL. Protein solutions were loaded into the silica cell and then gently refreshed with a syringe pump to prevent X-ray damage. To calculate the absolute intensity of protein, the empty cell and buffer were also measured at 37 °C. Two-dimensional (2D) diffraction patterns were collected by the Pilatus 2 M detector with a resolution of $1043 \times 981$ pixels of $172 \mu m \times 172 \mu m$ . Twenty sequential 2D images were collected with 0.5 s exposure time per frame. The 2D scattering patterns were then integrated into one-dimensional (1D) intensity curves by using Fit2D software from the European Synchrotron Radiation Facility. Frames with no radiation damage were used for further processing. The one-dimensional data were processed using ScÅtter and ATSAS software.

# MD simulations

The structures of proteins with nucleic acids for simulations were predicted by AlphaFold3. Protein and a large number of water molecules were filled in a cubic box. Sixteen chlorine counter ions were added to keep the system neutral in charge. The CHARMM36m force field was used for the complex and the CHARMM-modified TIP3P model was chosen for water. The simulations were carried out at 310 K. After the 4000-step energy-minimization procedure, the systems were heated and equilibrated for 100 ps in the NVT ensemble and 500 ps in the NPT ensemble. The 100-ns production simulations were carried out at 1 atm with the proper periodic boundary condition, and the integration step was set to 2 fs. The covalent bonds with hydrogen atoms were constrained by the LINCS algorithm. Lennard-Jones interactions were truncated at 12 Å with a force-switching function from 10 Å to 12 Å. The electrostatic interactions were calculated using the particle mesh Ewald method with a cutoff of 12 Å on an \~1 Å grid with a fourth-order spline. The temperature and pressure of the system are controlled by the velocity rescaling thermostat and the Parrinello-Rahman algorithm, respectively. All MD simulations were performed using GROMACS 2020.4 software packages.

# EMSA

To examine the loading of gDNA onto proteins, proteins and 3'-end FAM-labeled guide were incubated in 20 $\mu$ L of reaction buffer containing 15 mM Tris-HCl (pH 7.4), 200 mM NaCl for 20 min. The concentrations of 3'-end FAM-labeled guide and protein were fixed as 1 $\mu$ M and 2 $\mu$ M, respectively. Then the samples were mixed with 5 $\mu$ L 5× loading buffer (Tris-HCl (pH 7.4), 25% glycerin, Bromophenol blue) and resolved by 12% native PAGE. Nucleic acids were visualized using Gel Doc $^{TM}$ XR+.

# ACKNOWLEDGEMENTS

The authors acknowledge the Center for High-Performance Computing at Shanghai Jiao Tong University for computing resources. This work was supported by the National Natural Science Foundation of China (11974239; 62302291), the Innovation Program of Shanghai Municipal Education Commission (2019-01-07-00-02-E00076), Shanghai Jiao Tong University Scientific and Technological Innovation Funds (21X010200843), the Student Innovation Center at Shanghai Jiao Tong University, and Shanghai Artificial Intelligence Laboratory. L.Z. would like to thank Dr. Na Li from BL19U2 beamline of Shanghai Synchrotron Radiation Facility for the help with synchrotron X-ray measurements on No. h20pr0008.

# AUTHOR CONTRIBUTIONS

B. Zhou and L.Z. conceived the concept, designed the experiments, and wrote the original manuscript. B. Zhou, K.Y., and Y.T. developed the CPDiffusion. L.Z., B.W., and Q.L. performed the wet lab experiments. L.Z. performed MD simulations and structural analysis. B. Zhong conducted the bioinformatics analyses. B. Zhou, L.Z., P.L., and L.H. revised the manuscript.

# DATA AVAILABILITY

All the data are presented in the main text and Supplementary information.

# CODE AVAILABILITY

The model implementation can be found at https://github.com/bzho3923/CPDiffusion.

# CONFLICT OF INTEREST

B. Zhou, L.Z., B.W., and L.H. are inventors on a provisional patent application related to the described work. The other authors declare no competing interests.

# ADDITIONAL INFORMATION

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41421-024-00728-2.

Correspondence and requests for materials should be addressed to Lirong Zheng, Pietro Liò or Liang Hong.

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

# REFERENCES

1. Huang, P.-S., Boyken, S. E. & Baker, D. The coming of age of de novo protein design. Nature 537, 320–327 (2016).   
2. Pearce, R. & Zhang, Y. Deep learning techniques have significantly impacted protein structure prediction and protein design. Curr. Opin. Struct. Biol. 68, 194–207 (2021).   
3. Lu, H. et al. Machine learning-aided engineering of hydrolases for PET depolymerization. Nature 604, 662–667 (2022).   
4. Thean, D. G. et al. Machine learning-coupled combinatorial mutagenesis enables resource-efficient engineering of CRISPR-Cas9 genome editor activities. Nat. Commun. 13, 1–14 (2022).   
5. Tan, Y., Zhou, B., Zheng, L., Fan, G. & Hong, L. Semantical and geometrical protein encoding toward enhanced bioactivity and thermostability. \*Elife\* 13, RP98033 (2024).   
6. Repecka, D. et al. Expanding functional protein sequence spaces using generative adversarial networks. Nat. Mach. Intell. 3, 324–333 (2021).   
7. Dauparas, J. et al. Robust deep learning-based protein sequence design using proteinmpnn. Science 378, 49–56 (2022).   
8. Madani, A. et al. Large language models generate functional protein sequences across diverse families. Nat. Biotechnol. 41, 1099–1106 (2023).   
9. Watson, J. L. et al. De novo design of protein structure and function with rfdiffusion. Nature 620, 1089–1100 (2023).   
10. Sohl-Dickstein, J., Weiss, E., Maheswaranathan, N. & Ganguli, S. Deep unsupervised learning using nonequilibrium thermodynamics. In International Conference on Machine Learning, 2256–2265 (PMLR, 2015).   
11. Ho, J., Jain, A. & Abbeel, P. Denoising diffusion probabilistic models. Adv. Neural Inf. Process. Syst. 33, 6840–6851 (2020).   
12. Ramesh, A. et al. Zero-shot text-to-image generation. In International Conference on Machine Learning, 8821–8831 (PMLR, 2021).   
13. Ho, J. et al. Video diffusion models. Advances in Neural Information Processing Systems 35, 8633–8646 (2022).   
14. Lugmayr, A. et al. Repaint: inpainting using denoising diffusion probabilistic models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 11461–11471 (2022).   
15. Yi, K., Zhou, B., Shen, Y., Lio, P. & Wang, Y. G. Graph denoising diffusion for inverse protein folding. In Thirty-seventh Conference on Neural Information Processing Systems (2023).   
16. Corso, G., Stärk, H., Jing, B., Barzilay, R. & Jaakkola, T. S. Diffdock: diffusion steps, twists, and turns for molecular docking. In The Eleventh International Conference on Learning Representations (2023).   
17. Vignac, C. et al. Digress: Discrete denoising diffusion for graph generation. In The Eleventh International Conference on Learning Representations (2023).   
18. Hoogeboom, E., Satorras, V. G., Vignac, C. & Welling, M. Equivariant diffusion for molecule generation in 3D. In International Conference on Machine Learning, 8867–8887 (PMLR, 2022).   
19. Gruver, N. et al. Protein design with guided discrete diffusion. Adv. Neural Inf. Process. Syst. 36 (2024).   
20. Hegge, J. W., Swarts, D. C. & van der Oost, J. Prokaryotic argonaute proteins: novel genome-editing tools? Nat. Rev. Microbiol. 16, 5–11 (2018).   
21. Song, J. et al. Highly specific enrichment of rare nucleic acid fractions using thermus thermophilus argonaute with applications in cancer diagnostics. Nucleic Acids Res. 48, e19 (2020).   
22. Liu, Q. et al. Argonaute integrated single-tube pcr system enables supersensitive detection of rare mutations. Nucleic Acids Res. 49, e75 (2021).   
23. Wang, F. et al. Pfago-based detection of sars-cov-2. Biosens. Bioelectron. 177, 112932 (2021).   
24. Xun, G. et al. Argonaute with stepwise endonuclease activity promotes specific and multiplex nucleic acid detection. Bioresour. Bioprocess. 8, 1–12 (2021).   
25. Graver, B. A., Chakravarty, N. & Solomon, K. V. Prokaryotic argonautes for in vivo biotechnology and molecular diagnostics. Trends Biotechnol. 42, 61–73 (2024).   
26. Filius, M. et al. High-speed super-resolution imaging using protein-assisted dna-paint. Nano Lett. 20, 2264–2270 (2020).   
27. Chang, L. et al. Agofish: cost-effective in situ labelling of genomic loci based on dna-guided dttago protein. Nanoscale Horiz. 4, 918–923 (2019).

28. Toudji-Zouaz, A., Bertrand, V. & Barrišre, A. Imaging of native transcription and transcriptional dynamics in vivo using a tagged argonaute protein. Nucleic Acids Res. 49, e86 (2021).   
29. Vaiskunaite, R., Vainauskas, J., Morris, J. J., Potapov, V. & Bitinaite, J. Programmable cleavage of linear double-stranded dna by combined action of argonaute cbago from clostridium butyricum and nuclease deficient recbc helicase from E. coli. Nucleic Acids Res. 50, 4616–4629 (2022).   
30. Li, X. et al. Mesophilic argonaute-based isothermal detection of sars-cov-2. Front. Microbiol. 13, 957977 (2022).   
31. Qin, Y., Li, Y. & Hu, Y. Emerging argonaute-based nucleic acid biosensors. Trends Biotechnol. 40, 910–914 (2022).   
32. Kropocheva, E., Kuzmenko, A., Aravin, A. A., Esyunina, D. & Kulbachinskiy, A. A programmable pago nuclease with universal guide and target specificity from the mesophilic bacterium kurthia massiliensis. Nucleic Acids Res. 49, 4054–4065 (2021).   
33. Swarts, D. C. et al. Argonaute of the archaeon pyrococcus furiosus is a dna-guided nuclease that targets cognate dna. Nucleic Acids Res. 43, 5120–5129 (2015).   
34. Li, Y. et al. Comparison of crispr/cas and argonaute for nucleic acid tests. Trends Biotechnol. 41, 595–599 (2023).   
35. Orengo, C. et al. CATH – a hierarchic classification of protein domain structures. Structure 5, 1093–1109 (1997).   
36. Ingraham, J., Garg, V., Barzilay, R. & Jaakkola, T. Generative models for graph-based protein design. Adv. Neural Inf. Process. Syst. 32 (2019).   
37. Ryazansky, S., Kulbachinskiy, A. & Aravin, A. A. The expanded universe of prokaryotic argonaute proteins. MBio 9, 10–1128 (2018).   
38. Sheng, G. et al. Structure-based cleavage mechanism of thermus thermophilus argonaute dna guide strand-mediated dna target cleavage. Proc. Natl. Acad. Sci. USA 111, 652–657 (2014).   
39. Jumper, J. et al. Highly accurate protein structure prediction with AlphaFold. Nature 596, 583–589 (2021).   
40. Hegge, J. W. et al. Dna-guided DNA cleavage at moderate temperatures by clostridium butyricum argonaute. Nucleic Acids Res. 47, 5809–5821 (2019).   
41. Rivas, F. V. et al. Purified argonaute2 and an sirna form recombinant human risc. Nat. Struct. Mol. Biol. 12, 340–349 (2005).   
42. Wheeler, D. L. et al. Database resources of the national center for biotechnology information. Nucleic Acids Res. 36, D13–D21 (2007).   
43. Liu, Y. et al. A programmable omnipotent argonaute nuclease from mesophilic bacteria kurthia massiliensis. Nucleic Acids Res. 49, 1597–1608 (2021).   
44. Zheng, L. et al. Loosely-packed dynamical structures with partially-melted surface being the key for thermophilic argonaute proteins achieving high dna-cleavage activity. Nucleic Acids Res. 50, 7529–7544 (2022).   
45. Lisitskaya, L., Aravin, A. A. & Kulbachinskiy, A. DNA interference and beyond: structure and functions of prokaryotic argonaute proteins. Nat. Commun. 9, 5165 (2018).   
46. Shin, S. et al. Quantification of purified endogenous mirnas with high sensitivity and specificity. Nat. Commun. 11, 6033 (2020).   
47. Satorras, V. G., Hoogeboom, E. & Welling, M. E(n) equivariant graph neural networks. In International Conference On Machine Learning, 9323–9332 (2021).   
48. Edgar, R. C. Muscle: multiple sequence alignment with high accuracy and high throughput. Nucleic Acids Res. 32, 1792–1797 (2004).   
49. Crooks, G. E., Hon, G., Chandonia, J.-M. & Brenner, S. E. Weblogo: a sequence logo generator. Genome Res. 14, 1188–1190 (2004).   
50. Minh, B. Q. et al. Iq-tree 2: new models and efficient methods for phylogenetic inference in the genomic era. Mol. Biol. Evol. 37, 1530–1534 (2020).   
51. Sun, Z. Z. et al. Protocols for implementing an Escherichia coli based TX-TL cell-free expression system for synthetic biology. J. Vis. Exp. 79, e50762 (2013).   
52. Zheng, L. et al. Mn 2+-induced structural flexibility enhances the entire catalytic cycle and the cleavage of mismatches in prokaryotic argonaute proteins. Chem. Sci. 15, 5612–5626 (2024).

![](images/605db8730b5251ccb806c65d1c5a034d904433c56c5067d22d2f17cfa302c6fb.jpg)

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing,

adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2024