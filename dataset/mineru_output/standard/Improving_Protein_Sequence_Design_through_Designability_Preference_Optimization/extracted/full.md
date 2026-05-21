# Improving Protein Sequence Design through Designability Preference Optimization

Fanglei Xue $^{1,*}$ , Andrew Kubaney $^{2}$ , Zhichun Guo $^{2}$ , Joseph K. Min $^{2}$ , Ge Liu $^{3}$ , Yi Yang $^{4,\dagger}$ , David Baker $^{2\dagger}$

$^{1}$ University of Technology Sydney, $^{2}$ University of Washington

$^{3}$ University of Illinois Urbana-Champaign, $^{4}$ Zhejiang University

fanglei.xue@student.uts.edu.au, {akubaney, zcguo, joemin, dabaker}@uw.edu, geliu@illinois.edu, yangyics@zju.edu.cn

# Abstract

Protein sequence design methods have demonstrated strong performance in sequence generation for de novo protein design. However, as the training objective was sequence recovery, it does not guarantee designability—the likelihood that a designed sequence folds into the desired structure. To bridge this gap, we redefine the training objective by steering sequence generation toward high designability. To do this, we integrate Direct Preference Optimization (DPO), using AlphaFold pLDDT scores as the preference signal, which significantly improves the in silico design success rate. To further refine sequence generation at a finer, residue-level granularity, we introduce Residue-level Designability Preference Optimization (ResiDPO), which applies residue-level structural rewards and decouples optimization across residues. This enables direct improvement in designability while preserving regions that already perform well. Using a curated dataset with residue-level annotations, we fine-tune LigandMPNN with ResiDPO to obtain EnhancedMPNN, which achieves a nearly 3-fold increase in in silico design success rate (from 6.56% to 17.57%) on a challenging enzyme design benchmark.

# 1 Introduction

The computational design of proteins with specific functions has considerable potential for solving outstanding challenges in medicine and biotechnology $[1, 2, 3, 4]$ . Current computational protein design pipelines often decouple the problem into two stages—first generating a backbone structure, then “inverse folding” to assign a sequence predicted to adopt that backbone $[2, 5]$ . While significant progress has been made in protein sequence design (PSD) using deep learning $[6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]$ , surpassing traditional physics-based methods like Rosetta $[17]$ , there are remaining challenges. Existing methods primarily optimize for sequence recovery—the ability to reproduce native sequences given their backbones. However, for protein structure and function design success, what is most important is how closely the designed sequence folds to the designed target structure. As expected, there is a strong correlation between designability and experimental success for both protein binder design $[18]$ and enzyme design $[4]$ . The challenge is that state-of-the-art PSD models optimized for sequence recovery often exhibit poor designability $[19]$ . Hence, many sequences must be generated to identify a small number that are predicted to adopt the target structure, with 3% designability success rate for enzyme design using current pipelines like RFDiffusion coupled with ProteinMPNN $[2]$ . This is computationally very inefficient, hindering rapid iteration and experimental validation. There is an urgent need for methods that directly optimize for designability.

![](images/d854b81f866f35fe942e78716f1802704955849e09a22227ab26fe1015bf60c6.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["backbone"] -->|MPNN| B["sequence"]
    B -->|AF| C["per-residue pLDDT"]
    C -->|mean pLDDT| D["Output: 30, 44"]
```
</details>

Figure 1: ResiDPO enables precise protein sequence optimization by enabling residue-level designability. Vanilla RLHF methods often rely on sentence-level reward to choose positive $y_{w}$ and negative $y_{l}$ pairs, which can mask poorly predicted regions. Even if $y_{w}$ gets a higher mean pLDDT, it may still include some inaccurate local regions (red). ResiDPO overcomes this by selectively rewarding improvements in per-residue pLDDT for initially problematic regions (green: pLDDTs increase), while maintaining already confident regions (gray: pLDDTs bigger than 80). This decoupled strategy leads to more reliable and efficient optimization.

We set out to directly optimize a ProteinMPNN-like model inspired by the success of alignment techniques like Reinforcement Learning from Human Feedback (RLHF) [20] used to bridge objective gaps in large language models (LLMs) [21, 22]. We aimed to explicitly align PSD models towards generating sequences with high designability. Proteins offer advantages over natural language for this adaptation. First, instead of relying on subjective human preferences, we can leverage physics-based simulation [23] or high-accuracy structure predictors [24, 25]. We chose the predicted Local Distance Difference Test (pLDDT) score from AlphaFold2 [26], which correlates well with structural accuracy (Fig. 6) and provides a quantitative, objective reward signal for designability. Second, the fixed length of sequences designed for a specific backbone allows for fine-grained, residue-level reward assignment, unlike the sequence-level rewards typically used in LLMs.

Building on these insights, here we introduce Residue-level Designability Preference Optimization (ResiDPO), an adaptation of the Direct Preference Optimization (DPO) [27] framework tailored for protein design. Standard DPO, while effective for aligning language models using sequence-level preferences, faces challenges when applied naively to PSD. It optimizes a single loss function balancing preference learning against a KL-divergence term that regularizes towards the original model distribution. This can create conflicting gradients, especially when trying to significantly increase the probability of high-designability sequences. ResiDPO overcomes this by leveraging residue-level pLDDT scores as rewards. It decouples the DPO loss: for residues predicted to improve designability (e.g., low initial pLDDT), it prioritizes maximizing the preference reward signal; for residues already contributing positively to the structure (e.g., high pLDDT and high confidence from the base model), it prioritizes KL regularization to maintain learned structural features. This decoupling provides a clearer, more stable optimization target, directly enhancing designability without catastrophic forgetting (Fig. 1). We use ResiDPO to develop an improved model, EnhancedMPNN, which increases the design success rate nearly 3-fold on a range of challenging enzyme and binder design challenges.

Our contributions are summarized as follows:

- We frame the challenge of low designability in PSD as a critical objective misalignment problem, amenable to targeted alignment strategies inspired by reinforcement learning.   
- We propose ResiDPO, a novel alignment algorithm that adapts and extends DPO for protein design by leveraging objective, residue-level structural feedback (pLDDT) to decouple the optimization objective, enabling more effective learning of designability.   
- We curate and will release a large-scale dataset featuring residue-level pLDDT labels, providing a valuable resource for training and evaluating designability-focused PSD models.   
- We demonstrate empirically that our ResiDPO-finetuned model, EnhancedMPNN, achieves substantial improvements in in silico design success rates (nearly 3x for enzymes, 2x for binders), significantly reducing computational cost and accelerating the design-build-test cycle for functional proteins.

# 2 Related Work

Protein Sequence Design (Inverse Folding). Protein sequence design methods aim to generate amino acid sequences that fold into a desired 3D structure. These methods have seen significant progress, driven by advancements in graph neural networks and attention mechanisms. Early work like GraphTrans [6] extended the Transformer architecture [28] to capture long-range interactions in protein sequences by modeling sparse relationships between residues distant in sequence but proximal in 3D space. Geometric Vector Perceptrons (GVPs) [7] further enhanced it by incorporating geometric information, representing residues and their relationships as vectors and scalars. This approach was adopted by ESM-IF1 [29], which combined a GVP-based structure encoder with a GVP-Transformer to learn inter-residue interactions. GCA [30] focused on incorporating global context. ProteinMPNN [5] extends GraphTrans by introducing more geometry features and random decoding. PiFold [10] introduced a novel residue featurization, a PiGNN module, and further improved efficiency by dispensing with autoregressive decoding. More recent efforts have explored knowledge integration (KW-Design [15]) and adaptation of pre-trained language models (LM-Design [14], ZymCTRL [31], CarbonDesign [32]) for sequence design. These methods have collectively improved natural sequence recovery rates from approximately 40% to over 60%.

However, maximizing natural sequence recovery does not directly address the crucial aspect of designability—the ability of a designed sequence to fold into the target structure. As highlighted by Huang et al. [1], the space of natural sequences represents only a small fraction of possible sequences, and multiple sequences can fold into the same structure. Therefore, ensuring high designability is paramount. Unlike existing methods that primarily focus on recovering natural sequences, this work explicitly aims to improve the designability of protein sequence design methods.

Many proteins, particularly enzymes, do not function in isolation. They often require cofactors, such as ligands and metals, for activity. LigandMPNN [33] extends ProteinMPNN to incorporate ligand awareness. Given the challenges inherent in de novo enzyme design, we adopt LigandMPNN as our base model.

Preference learning. Self-supervised language models have demonstrated promising capability in completing zero-shot tasks. Before applying them to downstream tasks, aligning with human preferences has proven crucial for improving performance on downstream tasks. Early approaches employed reinforcement learning from human feedback (RLHF) $[20]$ to fine-tune models based on relative judgments of response quality. However, RLHF can be complex and challenging to implement. Direct Preference Optimization (DPO) $[27]$ significantly simplified this process by eliminating the need for an explicit reward model and instead directly optimizing a pairwise logistic loss based on preferences. Subsequent work has extended DPO by removing the Bradley-Terry assumption (IPO $[34]$ ), enabling listwise optimization (LiPO $[35]$ ), removing the requirement for a reference model (SimPO $[36]$ ), and so on. Recently, DPO has been applied to protein sequence design. Park et al. $[37]$ used DPO for peptide design, demonstrating improvements of 8% in structural similarity and 20% in sequence diversity. In this work, we focus on improving DPO to improve the designability of the designed sequences.

# 3 Methods

This section details Residue-level Designability Preference Optimization (ResiDPO), a novel training framework specifically designed to align protein sequence design (PSD) models with the objective of designability. We first contextualize PSD within the preference optimization paradigm, adapting concepts from Direct Preference Optimization (DPO) used in large language models (LLMs). We then describe our strategy for generating preference data leveraging quantitative protein quality metrics. Finally, we introduce the ResiDPO objective function, which overcomes limitations of standard DPO by decoupling preference learning and model regularization at the residue level.

# 3.1 Protein Design as Preference Optimization

The goal of protein sequence design is to generate an amino acid sequence $y = (y_{1},\dots,y_{L})$ that folds into a target backbone structure $x$ . While conventional PSD models are trained via sequence recovery (maximizing $P(y_{\text{native}}|x)$ ), this objective is often misaligned with the desired outcome: generating novel sequences $y$ that fold precisely to the structure $x$ (designability). Here, we frame

PSD as a preference optimization problem, aiming to increase the probability of sequences with high designability.

Drawing inspiration from alignment techniques in LLMs [20], we first adapt the Direct Preference Optimization (DPO) framework [27]. DPO optimizes a policy model $\pi_{\theta}$ to better satisfy preferences compared to a reference model $\pi_{ref}$ (typically the initial pre-trained model), using a dataset D of preference pairs $(y_{w}, y_{l})$ for a given prompt x, where $y_{w}$ is preferred over $y_{l}$ . The DPO objective maximizes the likelihood of preferred responses while regularizing against large deviations from the reference model via a KL divergence penalty:

$$
\mathcal {L} _ {D P O} \left(\pi_ {\theta}; \pi_ {r e f}\right) = - \mathbb {E} _ {\left(x, y _ {w}, y _ {l}\right) \sim \mathcal {D}} \left[ \log \sigma \left(\beta \log \frac {\pi_ {\theta} \left(y _ {w} \mid x\right)}{\pi_ {r e f} \left(y _ {w} \mid x\right)} - \beta \log \frac {\pi_ {\theta} \left(y _ {l} \mid x\right)}{\pi_ {r e f} \left(y _ {l} \mid x\right)}\right) \right], \tag {1}
$$

where $\sigma$ is the sigmoid function, and $\beta$ is a hyperparameter controlling the strength of the preference relative to the regularization. In our context, x is the target protein backbone structure, $y_{w}$ and $y_{l}$ are candidate amino acid sequences, $\pi_{ref}$ is the pre-trained PSD model (e.g., LigandMPNN), and $\pi_{\theta}$ is the model being fine-tuned.

For a quantitative measure of designability, we utilize the predicted Local Distance Difference Test (pLDDT) score derived from AlphaFold2 (AF2) [26]. The pLDDT score serves as a proxy for folding accuracy and stability, correlating well with experimental success and metrics like CαRMSD (Fig. 6). Thus, a sequence $y_w$ with a higher pLDDT score is considered preferable to a sequence $y_l$ with a lower score for the same target structure $x$ .

# 3.2 Preference Pair Generation

Effective DPO training relies on high-quality preference pairs $(y_{w}, y_{l})$ . While LLM alignment often requires a separate reward model or human labeling to score outputs, PSD benefits from objective quality metrics like pLDDT. To generate preference pairs for a given structure x, we first sample multiple candidate sequences using the reference model $\pi_{ref}$ . We then predict the structure and pLDDT score for each sampled sequence using AF2. Based on pLDDT scores, we explored different strategies for selecting $(y_{w}, y_{l})$ pairs:

Rejection Sampling: This approach is analogous to methods used in the post-training alignment of LLMs [38, 22], where outputs are scored by a reward model. In our context, for a given structure x, we identify the sequence with the highest pLDDT score in the sampled batch as the preferred sequence $y_{w}$ . Other sequences from the same batch, with lower pLDDT scores, are then randomly selected to serve as less preferred sequences $y_{l}$ , forming multiple pairs $(y_{w}, y_{l})$ . We adopt this method as a baseline for comparison.

Application Sampling: Inspired by practical protein design workflows where sequences below a certain quality threshold are discarded $[2, 4]$ , this method selects $y_{w}$ as a sequence with pLDDT > 80 and $y_{l}$ as a sequence with pLDDT < 75. However, the scarcity of high-pLDDT generations (pLDDT > 80) for many structures using current PSD models severely limits the number of preference pairs obtainable with this approach (Fig. 7), reducing dataset diversity.

Relative Sampling: To generate more preference pairs and better utilize the available data, this method selects any pair of sequences $(y_{i}, y_{j})$ generated for the same structure x such that their pLDDT scores differ by more than a predefined threshold $\delta$ : $pLDDT(y_{i}) - pLDDT(y_{j}) > \delta$ . The sequence with the higher pLDDT is designated $y_{w}$ , and the one with the lower score is $y_{l}$ .

Ablation studies indicated that Relative Sampling with a pLDDT difference threshold $\delta = 10$ yielded the best performance in downstream tasks. Therefore, we adopted this strategy for generating the preference dataset D used in subsequent experiments.

# 3.3 Residue-level Designability Preference Optimization (ResiDPO)

The standard DPO objective (Eq. 1) optimizes a single loss, implicitly balancing preference maximization and regularization (KL divergence from $\pi_{ref}$ ). In PSD, optimizing the entire sequence probability to favor $y_{w}$ can conflict with the KL constraint, particularly when substantial sequence changes are needed for improved designability. Modifying probabilities at certain residues to improve predicted local structure (higher pLDDT) inevitably increases the KL divergence, potentially hindering optimization or leading to instability.

Unlike variable-length text generation, protein design for a fixed backbone structure yields fixed-length sequences $(L)$ . This enables a residue-level analysis of designability via per-residue pLDDT scores, $pLDDT(y,i)$ for residue i in sequence y. ResiDPO leverages this granularity to decouple the optimization objectives. Instead of a single sequence-level objective, it applies targeted updates at the residue level, separating preference learning from constraint enforcement.

ResiDPO decomposes the loss into two components: Residue-level Preference Learning (RPL) and Residue-level Constraint Learning (RCL).

# 3.3.1 Residue-level Preference Learning (RPL)

RPL focuses the preference optimization on specific residue positions where the preferred sequence $y_{w}$ shows significant improvement in local predicted structure compared to the less preferred sequence $y_{l}$ . The RPL loss is defined as:

$$
\mathcal {L} _ {\mathrm{RPL}} = - \mathbb {E} _ {(x, y _ {w}, y _ {l}) \sim \mathcal {D}} \left[ \log \sigma \left(\sum_ {i \in \mathcal {I}} \frac {\log \pi_ {\theta} (y _ {w} ^ {i} | x) - \log \pi_ {\theta} (y _ {l} ^ {i} | x)}{| \mathcal {I} |}\right) \right], \tag {2}
$$

where $\mathcal{I}$ is the set of residue indices $i$ where the pLDDT difference exceeds a margin $\alpha$ :

$$
\mathcal {I} = \{i \mid p L D D T (y _ {w}, i) - p L D D T (y _ {l}, i) > \alpha \}. \tag {3}
$$

Here, $y_{k}$ , i denotes the amino acid at position i of sequence $y_{k}$ . This loss term encourages the model $\pi_{\theta}$ to increase the relative log-probability of preferred residues, specifically at positions deemed important for improving designability.

If no residues satisfy the condition $(\mathcal{I} = \phi)$ , indicating similar local pLDDT profiles or global differences, we revert to a sequence-level preference signal by setting $I = \{1, ..., L\}$ for that pair, effectively applying the standard DPO logic over the entire sequence.

# 3.3.2 Residue-level Constraint Learning (RCL)

RCL aims to preserve the knowledge of the reference model $\pi_{ref}$ at positions that are already well-structured and confidently predicted, preventing catastrophic forgetting and maintaining structural integrity. It applies a KL-divergence penalty at specific residue positions:

$$
\mathcal {L} _ {\mathrm{RCL}} = \mathbb {E} _ {(x, y _ {w}, y _ {l}) \sim \mathcal {D}} \left[ \sum_ {j \in \mathcal {J}} \frac {\pi_ {r e f} (y _ {w} ^ {j} | x) \cdot \log \frac {\pi_ {r e f} (y _ {w} ^ {j} | x)}{\pi_ {\theta} (y _ {w} ^ {j} | x)}}{| \mathcal {J} |} \right], \tag {4}
$$

where

$$
\mathcal {J} = \{j \mid p L D D T (y _ {w}, j) > \beta \cap \pi_ {r e f} (y _ {w}, j | x) > \gamma \} \tag {5}
$$

is the set of residue positions $j$ where the pLDDT is above a threshold $\beta$ and the reference model's probability exceeds a confidence threshold $\gamma$ . The RCL loss encourages $\pi_{\theta}$ to stay close to $\pi_{ref}$ at these "high-quality, high-confidence" positions $\mathcal{J}$ .

# 3.3.3 Combined ResiDPO Loss

The final ResiDPO loss function combines the residue-level preference learning and constraint learning terms:

$$
\mathcal {L} _ {\text { ResiDPO }} = \mathcal {L} _ {\mathrm{RPL}} + \lambda \mathcal {L} _ {\mathrm{RCL}}, \tag {6}
$$

where $\lambda$ is a hyperparameter balancing the strength of the preference signal against the constraint encouraging preservation of the reference model's reliable predictions. This decoupled, residue-level optimization allows ResiDPO to more effectively navigate the complex trade-off between improving designability (via RPL) and maintaining model stability and learned structural features (via RCL), leading to improved performance in generating designable protein sequences.

# 4 Experiments

In this section, we present the results of our proposed ResiDPO for protein sequence design. We begin by describing the construction of our training and evaluation dataset, followed by an ablation study of key hyperparameters. Then we demonstrate the practical impact of ResiDPO on a challenging enzyme design benchmark. Finally, we present a detailed analysis of ResiDPO's performance compared to standard DPO.

# 4.1 PDB-D Dataset and Evaluation Metrics

To train and evaluate our models, we curated PDB-D, a diverse and high-quality dataset of protein structures with corresponding per-residue pLDDT labels using AlphaFold2 (AF2) [26]. To ensure the data quality, we curated monomeric structures from the Protein Data Bank (PDB) [39] determined by X-ray crystallography with a resolution better than 3.5 Å. We restricted our dataset to proteins shorter than 1,000 residues for three principal reasons: (1) AF2 structure prediction for larger proteins is computationally demanding; (2) current backbone generation models often encounter challenges in designing very large structures; and (3) shorter protein sequences are frequently preferred in practical applications. To prevent data leakage, we adopted a rigorous data-splitting strategy. Structures released after September 30, 2021, were designated as the validation set, consistent with prior work [40]. We performed structure-based clustering and treated clusters containing any validation structure as validation clusters. All structures in the remaining clusters formed the training set. This process resulted in a training set of 19,203 structures and a validation set of 1,690 representative structures. For each structure, we used LigandMPNN [33] to generate eight sequences at a temperature of 1.0 to encourage diversity. These sequences were then predicted by AF2 to obtain per-residue pLDDT scores (Fig. 1).

As described above, to evaluate the designability of sequences on design benchmarks, we employ the gold standard: running full AF2 predictions. We evaluated design success based on the quality of the predicted AF2-structures and pLDDT scores. However, this approach incurs significant computational cost. To enable efficient iteration and evaluation during our extensive ablation studies, we propose the new metric pLDDT Accuracy. Unlike the full AF2 evaluation used for the final benchmark, pLDDT Accuracy is an efficient proxy that measures the correlation between the model's output likelihood for a validation sequence and the sequence's actual pLDDT score. This allows us to effectively evaluate the model's success in learning to generate sequences likely to be designable (i.e., achieve high pLDDT) without the computational burden of running AF2 for every ablation configuration. We also track sequence recovery on the LigandMPNN validation set to understand how far the model moves from the original output distribution.

# 4.2 Experimental Details

Due to the importance of ligand context in enzyme design, we employed LigandMPNN $[33]$ , a ligand-aware variant of ProteinMPNN, as our base model. We first conducted a comprehensive grid search to optimize hyperparameters for standard DPO. Subsequently, we utilized these optimized hyperparameters in our proposed ResiDPO method. Unless otherwise stated, all training runs utilized the Adam $[41]$ optimizer with a learning rate of 5e-7 for 100,000 iterations. We implemented a learning rate schedule consisting of a 3% warmup period followed by cosine annealing decay. The training was distributed across two L40 GPUs, utilizing a total batch size of 8 with a gradient accumulation factor of 16.

For ResiDPO, we employed the following parameter settings: $\alpha = 10$ , $\beta = 80$ , $\gamma = 0.5$ , and $\lambda = 0.01$ . We set $\beta$ to 80 based on the observation that, in most practical protein design applications, a pLDDT score greater than 80 generally indicates sufficient designability. Since $\beta$ and $\gamma$ are highly correlated, this choice helps reduce the search space, allowing us to only look for the best value for $\gamma$ .

# 4.3 Design Benchmark Results

# 4.3.1 Enzyme Design Benchmark

To evaluate the performance of ResiDPO, we used the enzyme active site scaffolding benchmark from RFDiffusion2 [42]. This benchmark provides five enzymes from five EC classes with defined catalytic pockets. For each enzyme, we generated 1,000 backbones based on the catalytic pocket (Tab. 2) using RFDiffusion2 and designed eight sequences per backbone using LigandMPNN, DPO-finetuned LigandMPNN, and ResiDPO-finetuned LigandMPNN (EnhancedMPNN) at a temperature of 0.1. The catalytic residues were fixed (undesigned) throughout both backbone and sequence generation processes. We assessed design success based on the criteria of pLDDT > 80 and Cα RMSD < 1.5 Å.

![](images/70d9fbd47db4b9318cd92c116f983f6b7d6ba9dc4f8ca1fa0bebe63fc407430c.jpg)

<details>
<summary>bar</summary>

| Enzyme | LigandMPNN | DPO  | ResIDPO |
|--------|------------|------|---------|
| EC1    | 2          | 3    | 5       |
| EC2    | 7          | 14   | 19      |
| EC3    | 8          | 14   | 20      |
| EC4    | 14         | 25   | 32      |
| EC5    | 3          | 7    | 12      |
</details>

![](images/4f84bed43d59324164cdbd905a2c1c52871dc13a9f9961aea4647c885de1594b.jpg)

<details>
<summary>bar</summary>

| Enzyme | LigandMPNN | DPO  | ResiDPO |
| ------ | ---------- | ---- | ------- |
| EC1    | 10         | 12   | 17      |
| EC2    | 20         | 35   | 43      |
| EC3    | 23         | 36   | 45      |
| EC4    | 35         | 52   | 60      |
| EC5    | 10         | 22   | 34      |
</details>

![](images/a531dbd87ad4a0f27ff96339034940b54210c3a96cb266ac72d4d11bb262f81f.jpg)

<details>
<summary>bar</summary>

| Binding Target | LigandMPNN | DPO  | ResIDPO |
| -------------- | ---------- | ---- | ------- |
| PDL1           | 20         | 32   | 43      |
| IL7Ra          | 2          | 3    | 6       |
| TrkA           | 2          | 5    | 10      |
| HA             | 2          | 3    | 3       |
| INSR           | 8          | 9    | 15      |
</details>

![](images/1d0cb4c8214715f99460154d3ccdad705f408097be3b1f6694641998d0be5156.jpg)

<details>
<summary>bar</summary>

| Binding Target | LigandMPNN | DPO  | ResIDPO |
| -------------- | ---------- | ---- | ------- |
| PDL1           | 60         | 70   | 75      |
| IL7Ra          | 8          | 15   | 28      |
| TrkA           | 12         | 14   | 30      |
| HA             | 8          | 10   | 15      |
| INSR           | 30         | 30   | 40      |
</details>

Figure 2: Design success rates for LigandMPNN, DPO-finetuned LigandMPNN, and ResiDPO-finetuned LigandMPNN (EnhancedMPNN) on the enzyme design (a) and binder design (b) benchmarks. EnhancedMPNN, trained with our ResiDPO method to directly optimize for designability, demonstrates significantly higher design success rates. This enhanced designability allows for the successful sequence design of traditionally "undesignable" backbones. The consistent improvement observed in the binder design benchmark highlights the generality of the ResiDPO approach for improving designability across diverse protein design problems, including protein-protein interaction.

As illustrated in Fig. 2a, ResiDPO significantly improved the sequence design success rate compared to both LigandMPNN and DPO. EnhancedMPNN achieved an average sequence design success rate of 17.57%, a nearly threefold improvement over ligandMPNN (6.56%). This improvement was consistent across all five enzymes. Furthermore, the increased designability also led to a significant increase in backbone success rate (i.e., fraction of backbones with at least one successful sequence), from 19.74% for LigandMPNN to 40.34% for EnhancedMPNN. This indicates that ResiDPO not only improves sequence design but also expands the set of designable backbones, potentially recalls more designable de novo proteins, and saves significant computational resources.

# 4.3.2 Binder Design Benchmark

To assess the generalization capabilities of our approach beyond the monomeric proteins prevalent in the PDB-D training dataset, we evaluated ResiDPO on a challenging protein binder design task. We utilized the binder benchmark set introduced by RFdiffusion $[2]$ , for which models must design sequences that promote specific inter-chain interactions. For each target protein in the benchmark, 100 backbone structures were generated using RFdiffusion. Subsequently, for each backbone, the baseline LigandMPNN, the DPO-finetuned LigandMPNN, and the ResiDPO-finetuned LigandMPNN were tasked with designing eight sequences. Following RFdiffusion, the in silico success of a designed sequence was defined by three criteria: inter-chain PAE < 10, Cα RMSD < 1 Å, and pLDDT > 80. As shown in Fig. 2b, the baseline LigandMPNN achieved a sequence design success rate of 7.07%. Fine-tuning with standard DPO modestly increased this rate to 10.40%. EnhancedMPNN, leveraging ResiDPO, achieved a sequence design success rate of 16.07%. This represents a substantial improvement, more than doubling (approximately 2.27-fold) the success rate of the baseline LigandMPNN. These results demonstrate that ResiDPO, despite not being explicitly trained on protein complexes or interaction data, confers a strong generalization for improving designability in complex multichain systems.

# 4.4 Ablation Study

Our ablation studies validate the design of ResiDPO by systematically evaluating its core components and hyperparameter sensitivities. We first established that Relative Sampling is the optimal strategy for generating preference pairs for the DPO baseline, yielding a pLDDT accuracy of 62.11% (Tab. 1). Isolating our Residue-level Preference Learning (RPL) component improved pLDDT to 63.44% but at the cost of sequence recovery (54.23%). The full ResiDPO algorithm, which integrates RPL with Residue-level Constraint Learning (RCL), achieved the highest pLDDT accuracy of 66.08% while maintaining strong sequence recovery (55.56%). This demonstrates that RCL is crucial for preventing knowledge degradation from the pretrained model, synergizing with RPL to effectively learn preferences without catastrophic forgetting.

Table 1: Comparison of different sampling methods and loss components of ResiDPO on the validation set. The best results of each section are labeled in bold. 

<table><tr><td>Sampling</td><td>Method</td><td>Seq. Recovery</td><td>pLDDT Acc.</td></tr><tr><td>-</td><td>LigandMPNN</td><td>57.63</td><td>57.71</td></tr><tr><td>Rejection Sampling</td><td>DPO</td><td>56.86</td><td>61.23</td></tr><tr><td>Application Sampling</td><td>DPO</td><td>56.29</td><td>61.67</td></tr><tr><td>Relative Sampling</td><td>DPO</td><td>57.03</td><td>62.11</td></tr><tr><td>Relative Sampling</td><td>RPL</td><td>54.23</td><td>63.44</td></tr><tr><td>Relative Sampling</td><td>ResiDPO</td><td>55.56</td><td>66.08</td></tr></table>

![](images/7413bc0884d9a2d71d18d317934ee9f7fd638af72e586907d82d57ca3a051ee2.jpg)

<details>
<summary>line</summary>

| Residual Reward Margin (α) | Seq. Recovery (%) | pLDDT Accuracy (%) |
| -------------------------- | ----------------- | ------------------ |
| 5                          | 56.0              | 56.0               |
| 10                         | 57.0              | 55.5               |
| 20                         | 56.0              | 54.5               |
| 30                         | 56.0              | 55.0               |
| 40                         | 56.0              | 56.5               |
</details>

![](images/e5b0146242d735b128232adf5c8fe1767da758bbb1ace0cb1d293c567eed8cdf.jpg)

<details>
<summary>line</summary>

| Constraint Confidence Threshold (γ) | Seq. Recovery (%) | pLDDT Accuracy (%) |
| ---------------------------------- | ----------------- | ------------------ |
| 0.1                                | 54.0              | 66.0               |
| 0.3                                | 55.5              | 66.0               |
| 0.5                                | 56.5              | 66.0               |
| 0.7                                | 53.5              | 65.0               |
</details>

![](images/64eb35c747a54908a652494f5f4a543bded6441443207c93be55111118d00713.jpg)

<details>
<summary>line</summary>

| Loss Weight (λ) | Seq. Recovery (%) | pLDDT Accuracy (%) |
| --------------- | ----------------- | ------------------ |
| 0               | 55                | 62                 |
| 0.01            | 57                | 64                 |
| 0.1             | 55                | 65                 |
| 1               | 53                | 66                 |
</details>

![](images/e59eef98e209bed82ac8d32bca6904f8786da2bda5b654bfe94e6be6553ed086.jpg)

<details>
<summary>line</summary>

| pLDDT Margin (δ) | Seq. Recovery (%) | pLDDT Accuracy (%) |
| ---------------- | ----------------- | ------------------ |
| 10               | 56.0              | 65.5               |
| 20               | 54.5              | 65.8               |
| 30               | 56.0              | 66.0               |
</details>

Figure 3: Ablations on the hyperparameters of ResiDPO. The marker size N in panels a and d indicates the number of selected residues Paris ( $|I|$ ) and remaining backbones, separately.

Key hyperparameters were meticulously tuned for ResiDPO to balance performance and robustness (Fig. 3). The PRL margin ( $\alpha = 10$ ), RCL confidence threshold ( $\gamma = 0.5$ ), and loss weight ( $\lambda = 0.01$ ) were identified to maximize pLDDT accuracy with decent sequence recovery. For preference pair construction, a pLDDT margin of $\delta = 10$ was chosen over $\delta = 30$ ; while both yielded similar top pLDDT scores, $\delta = 10$ offered a significantly larger and more diverse training set (9,557 vs. 1,283 pairs), promoting better generalization.

# 4.5 What makes it different: How ResiDPO Enhances Protein Designability?

To understand the mechanisms by which ResiDPO enhances designability, we analyzed the changes in amino acid composition induced by EnhancedMPNN on both natural (validation set from PDB-D) and designed (enzyme benchmark) backbones.

We generated confusion matrices (Fig. 10) to visualize the residue substitutions introduced by EnhancedMPNN. A consistent trend emerged across both natural and designed backbones: EnhancedMPNN tended to introduce more charged residues, particularly Glutamic Acid (E), Lysine (K), and Arginine (R). Almost 50% of the original amino acids that were originally Alanine (A), Glutamine (Q), Serine (S), and Threonine (T) are mutated to others by EnhancedMPNN. Proline (P) and Glycine (G) remained largely unchanged.

We also compare the overall amino acid distributions generated by different methods for both types of backbones (Fig. 4). The observed trends aligned with the residue-level analysis. Notably, Alanine (A) abundance is significantly reduced in designed backbones, particularly with ResiDPO. While DPO and ResiDPO generally exhibit similar trends, ResiDPO often induces more pronounced changes. For instance, both methods tend to decrease the frequency of Alanine (A) and increase the frequency of Glutamic acid (E) in both natural and designed backbones, but ResiDPO's effect is considerably stronger.

The overall sequence distribution changes can be understood by considering how amino acid sequences determine protein 3D structures. To a first approximation, polar and charged residues are on the protein surface, where they can interact with water, while hydrophobic residues are buried away from water in the protein core. Structure prediction methods such as AF2, learn these (and many other) patterns. Alanine residues can be buried or exposed, and hence are somewhat ambiguous, as are the small polar residues serine and threonine. In contrast, glycine and proline have unique conformational preferences, making them relatively unambiguous (glycine can adopt conformations inaccessible to other residues, while proline is limited to a subset of local conformations). Hence the EnhancedMPNN overall can be viewed as reducing the ambiguity in the sequence-structure mapping, which increases the AF2 predicted confidence.

![](images/e215aa40dce68851d3722446f4d2b4fd50a1ae254c81abae84f4829399c30aa7.jpg)

<details>
<summary>bar</summary>

| Amino Acid | LigandMPNN | DPO  | ResIDPO |
| ---------- | ---------- | ---- | ------- |
| A          | 10.0       | 9.5  | 6.0     |
| C          | 0.0        | 0.0  | 0.0     |
| D          | 6.0        | 6.0  | 6.0     |
| E          | 8.0        | 10.0 | 14.0    |
| F          | 4.0        | 4.0  | 4.0     |
| G          | 7.0        | 7.0  | 6.0     |
| H          | 1.0        | 1.0  | 1.0     |
| I          | 5.0        | 5.0  | 6.0     |
| K          | 6.0        | 7.0  | 9.0     |
| L          | 11.0       | 11.0 | 11.0    |
| M          | 1.0        | 1.0  | 1.0     |
| N          | 4.0        | 3.0  | 2.5     |
| P          | 6.0        | 6.0  | 7.0     |
| Q          | 1.5        | 1.5  | 1.0     |
| R          | 5.0        | 5.0  | 5.5     |
| S          | 4.5        | 4.0  | 2.5     |
| T          | 6.0        | 5.0  | 4.0     |
| V          | 7.5        | 7.5  | 6.0     |
| W          | 1.0        | 1.0  | 1.0     |
| Y          | 4.0        | 4.0  | 4.0     |
</details>

![](images/3e5df3d64de3834d97159417143650269311e0baafd9b463000b18f4320f0274.jpg)

<details>
<summary>bar</summary>

| Position | LigandMPNN | DPO | ResiDPO |
| -------- | ---------- | --- | ------- |
| A        | 24         | 22  | 11      |
| C        | 0          | 0   | 0       |
| D        | 5          | 4   | 0       |
| E        | 10         | 13  | 21      |
| F        | 2          | 0   | 2       |
| G        | 7          | 6   | 6       |
| H        | 1          | 0   | 0       |
| I        | 4          | 0   | 6       |
| K        | 3          | 4   | 9       |
| L        | 12         | 12  | 12      |
| M        | 2          | 0   | 2       |
| N        | 1          | 0   | 1       |
| P        | 3          | 0   | 3       |
| Q        | 1          | 0   | 1       |
| R        | 9          | 9   | 9       |
| S        | 3          | 0   | 2       |
| T        | 5          | 0   | 2       |
| V        | 8          | 7   | 7       |
| W        | 1          | 0   | 1       |
| Y        | 2          | 0   | 2       |
</details>

Figure 4: Comparison of amino acid distributions generated by different methods on natural backbones (left) and designed backbones (right).

# 4.6 How many backbones are needed for effective optimization?

Beyond enhancing sequence designability, ResiDPO offers promise for optimizing other functional properties, particularly those constrained by the high cost of wet-lab experiments and data acquisition. We assessed its data efficiency by comparing ResiDPO against DPO using varying numbers of randomly selected training backbones (Fig. 5).

ResiDPO demonstrated a clear advantage, particularly in low-data regimes. With only 100 samples, DPO's pLDDT accuracy declined, while ResiDPO, leveraging its targeted residual-level supervision, learned effectively. Notably, ResiDPO with just 1k samples achieved comparable pLDDT accuracy (63.44%) to DPO with 19k samples—a significant data efficiency gain. Given that only 502 of the randomly sampled backbones met our selection criterion ( $\delta = 10$ ), our findings suggest that ResiDPO can

![](images/9875797a30eec3b0f7fa4a04307f15ca9cefa3725119d1a9a1ec6bb4e96b007b.jpg)

<details>
<summary>line</summary>

| Training Samples | DPO   | ResiDPO |
| ---------------- | ----- | ------- |
| 0                | 57.5  | 57.5    |
| 100              | 57.0  | 60.0    |
| 1000             | 61.5  | 63.5    |
| 5000             | 62.0  | 65.5    |
| 7500             | 63.0  | 66.0    |
</details>

Figure 5: ResiDPO achieves good performance with only a thousand training samples.

achieve substantial performance improvements with a modest set of $\sim$ 500 carefully chosen backbones, highlighting its practical applicability for broader, resource-constrained optimization tasks.

# 5 Conclusion

In this work, we introduced Residue-level Designability Preference Optimization (ResiDPO), a novel training strategy designed to bridge the gap between training sequence recovery and inference designability. By performing per-residue comparison, we effectively decouple the traditionally conflicting objectives of Direct Preference Optimization (DPO) into two distinct components: reward learning from improved positions and constraint learning for already well-predicted positions. This refined approach provides a more targeted and effective optimization process, leading to a nearly three-fold increase in design success for enzymes and a two-fold improvement for protein binders. What's more, by making previously undesignable backbones designable, ResiDPO meaningfully expands the designable space for both backbones and sequences, potentially prompting advancements in backbone design methodologies. While we have demonstrated the efficacy of ResiDPO using LigandMPNN, the method is architecture-agnostic and readily generalizable to other sequence design models. ResiDPO can also be readily generalized to a wide range of design tasks to improve properties such as stability and expressibility. Experimental characterization of EnhancedMPNN-generated sequences will reveal whether the enhanced in silico foldability translates to greater control over structure and higher design success rates.

# References

[1] Po-Ssu Huang, Scott E. Boyken, and David Baker. The coming of age of de novo protein design. Nature, 537(7620):320–327, September 2016.   
[2] Joseph L. Watson, David Juergens, Nathaniel R. Bennett, Brian L. Trippe, Jason Yim, Helen E. Eisenach, Woody Ahern, Andrew J. Borst, Robert J. Ragotte, Lukas F. Milles, Basile I. M. Wicky, Nikita Hanikel, Samuel J. Pellock, Alexis Courbet, William Sheffler, Jue Wang, Preetham Venkatesh, Isaac Sappington, Susana Vázquez Torres, Anna Lauko, Valentin De Bortoli, Emile Mathieu, Sergey Ovchinnikov, Regina Barzilay, Tommi S. Jaakkola, Frank DiMaio, Minkyung Baek, and David Baker. De novo design of protein structure and function with RFdiffusion. Nature, pages 1–3, July 2023.   
[3] Susana Vázquez Torres, Melisa Benard Valle, Stephen P. Mackessy, Stefanie K. Menzies, Nicholas R. Casewell, Shirin Ahmadi, Nick J. Burlet, Edin Muratspahić, Isaac Sappington, Max D. Overath, Esperanza Rivera-de-Torre, Jann Ledergerber, Andreas H. Laustsen, Kim Boddum, Asim K. Bera, Alex Kang, Evans Brackenbrough, Iara A. Cardoso, Edouard P. Crittenden, Rebecca J. Edge, Justin Decarreau, Robert J. Ragotte, Arvind S. Pillai, Mohamad Abedi, Hannah L. Han, Stacey R. Gerben, Analisa Murray, Rebecca Skotheim, Lynda Stuart, Lance Stewart, Thomas J. A. Fryer, Timothy P. Jenkins, and David Baker. De novo designed proteins neutralize lethal snake venom toxins. Nature, 639(8053):225–231, March 2025.   
[4] Donghyo Kim, Seth M. Woodbury, Woody Ahern, Indrek Kalvet, Nikita Hanikel, Saman Salike, Samuel J. Pellock, Anna Lauko, Donald Hilvert, and David Baker. Computational Design of Metallohydrolases, November 2024.   
[5] J. Dauparas, I. Anishchenko, N. Bennett, H. Bai, R. J. Ragotte, L. F. Milles, B. I. M. Wicky, A. Courbet, R. J. de Haas, N. Bethel, P. J. Y. Leung, T. F. Huddy, S. Pellock, D. Tischer, F. Chan, B. Koepnick, H. Nguyen, A. Kang, B. Sankaran, A. K. Bera, N. P. King, and D. Baker. Robust deep learning–based protein sequence design using ProteinMPNN. Science, 378(6615):49–56, October 2022.   
[6] John Ingraham, Vikas Garg, Regina Barzilay, and Tommi Jaakkola. Generative Models for Graph-Based Protein Design. In NeurIPS, volume 32. Curran Associates, Inc., 2019.   
[7] Bowen Jing, Stephan Eismann, Patricia Suriana, Raphael John Lamarre Townshend, and Ron Dror. Learning from Protein Structure with Geometric Vector Perceptrons. In ICLR, October 2020.   
[8] Yufeng Liu, Lu Zhang, Weilun Wang, Min Zhu, Chenchen Wang, Fudong Li, Jiahai Zhang, Houqiang Li, Quan Chen, and Haiyan Liu. Rotamer-free protein sequence design based on deep learning and self-consistency. Nature Computational Science, 2(7):451–462, July 2022.   
[9] Jue Wang. Protein sequence design by deep learning. Nature Computational Science, 2(7):416–417, July 2022.   
[10] Zhangyang Gao, Cheng Tan, and Stan Z. Li. PiFold: Toward effective and efficient protein inverse folding. In ICLR, September 2022.   
[11] Namrata Anand, Raphael Eguchi, Irimpan I. Mathews, Carla P. Perez, Alexander Derry, Russ B. Altman, and Po-Ssu Huang. Protein sequence design with a learned potential. Nature Communications, 13(1):746, February 2022.   
[12] Moksh Jain, Emmanuel Bengio, Alex Hernandez-Garcia, Jarrid Rector-Brooks, Bonaventure F. P. Dossou, Chanakya Ajit Ekbote, Jie Fu, Tianyu Zhang, Michael Kilgour, Dinghuai Zhang, Lena Simine, Payel Das, and Yoshua Bengio. Biological Sequence Design with GFlowNets. In Proceedings of the 39th International Conference on Machine Learning, pages 9786–9801. PMLR, June 2022.   
[13] Xinyi Zhou, Guangyong Chen, Junjie Ye, Ercheng Wang, Jun Zhang, Cong Mao, Zhanwei Li, Jianye Hao, Xingxu Huang, Jin Tang, and Pheng Ann Heng. ProRefiner: An entropy-based refining strategy for inverse protein folding with global graph attention. Nature Communications, 14(1):7434, November 2023.

[14] Zaixiang Zheng, Yifan Deng, Dongyu Xue, Yi Zhou, Fei Ye, and Quanquan Gu. Structure-informed Language Models Are Protein Designers. In ICML, June 2023.   
[15] Zhangyang Gao, Cheng Tan, Xingran Chen, Yijie Zhang, Jun Xia, Siyuan Li, and Stan Z. Li. KW-Design: Pushing the Limit of Protein Design via Knowledge Refinement. In The Twelfth International Conference on Learning Representations, October 2023.   
[16] Zhangyang Gao, Jue Wang, Cheng Tan, Lirong Wu, Yufei Huang, Siyuan Li, Zhirui Ye, and Stan Z. Li. UniIF: Unified Molecule Inverse Folding. In NeurIPS. arXiv, May 2024.   
[17] Daniel Zaidman, Jaime Prilusky, and Nir London. PROsettaC: Rosetta Based Modeling of PROTAC Mediated Ternary Complexes. Journal of Chemical Information and Modeling, 60(10):4894–4903, October 2020.   
[18] Nathaniel R. Bennett, Brian Coventry, Inna Goreshnik, Buwei Huang, Aza Allen, Dionne Vafeados, Ying Po Peng, Justas Dauparas, Minkyung Baek, Lance Stewart, Frank DiMaio, Steven De Munck, Savvas N. Savvides, and David Baker. Improving de novo protein binder design with deep learning. Nature Communications, 14(1):2625, May 2023.   
[19] Fei Ye, Zaixiang Zheng, Dongyu Xue, Yuning Shen, Lihao Wang, Yiming Ma, Yan Wang, Xinyou Wang, Xiangxin Zhou, and Quanquan Gu. ProteinBench: A Holistic Evaluation of Protein Foundation Models. https://arxiv.org/abs/2409.06744v1, September 2024.   
[20] Paul F. Christiano, Jan Leike, Tom B. Brown, Miljan Martic, Shane Legg, and Dario Amodei. Deep reinforcement learning from human preferences. In NeurIPS, NIPS'17, pages 4302–4310, Red Hook, NY, USA, December 2017. Curran Associates Inc.   
[21] Llama 3.2: Revolutionizing edge AI and vision with open, customizable models. https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/.   
[22] DeepSeek-AI. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning, January 2025.   
[23] Tong Wang, Xinheng He, Mingyu Li, Yatao Li, Ran Bi, Yusong Wang, Chaoran Cheng, Xiangzhen Shen, Jiawei Meng, He Zhang, Haiguang Liu, Zun Wang, Shaoning Li, Bin Shao, and Tie-Yan Liu. Ab initio characterization of protein molecular dynamics with AI2BMD. Nature, 635(8040):1019–1027, November 2024.   
[24] Andrew W. Senior, Richard Evans, John Jumper, James Kirkpatrick, Laurent Sifre, Tim Green, Chongli Qin, Augustin Žídek, Alexander W. R. Nelson, Alex Bridgland, Hugo Penedones, Stig Petersen, Karen Simonyan, Steve Crossan, Pushmeet Kohli, David T. Jones, David Silver, Koray Kavukcuoglu, and Demis Hassabis. Improved protein structure prediction using potentials from deep learning. Nature, 577(7792):706–710, January 2020.   
[25] Minkyung Baek, Frank DiMaio, Ivan Anishchenko, Justas Dauparas, Sergey Ovchinnikov, Gyu Rie Lee, Jue Wang, Qian Cong, Lisa N. Kinch, R. Dustin Schaeffer, Claudia Millán, Hahnbeom Park, Carson Adams, Caleb R. Glassman, Andy DeGiovanni, Jose H. Pereira, Andria V. Rodrigues, Alberdina A. van Dijk, Ana C. Ebrecht, Diederik J. Opperman, Theo Sagmeister, Christoph Buhlheiler, Tea Pavkov-Keller, Manoj K. Rathinaswamy, Udit Dalwadi, Calvin K. Yip, John E. Burke, K. Christopher Garcia, Nick V. Grishin, Paul D. Adams, Randy J. Read, and David Baker. Accurate prediction of protein structures and interactions using a three-track neural network. Science, 373(6557):871–876, August 2021.   
[26] John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Michael Figurnov, Olaf Ronneberger, Kathryn Tunyasuvunakool, Russ Bates, Augustin Žídek, Anna Potapenko, Alex Bridgland, Clemens Meyer, Simon A. A. Kohl, Andrew J. Ballard, Andrew Cowie, Bernardino Romera-Paredes, Stanislav Nikolov, Rishub Jain, Jonas Adler, Trevor Back, Stig Petersen, David Reiman, Ellen Clancy, Michal Zielinski, Martin Steinegger, Michalina Pacholska, Tamas Berghammer, Sebastian Bodenstein, David Silver, Oriol Vinyals, Andrew W. Senior, Koray Kavukcuoglu, Pushmeet Kohli, and Demis Hassabis. Highly accurate protein structure prediction with AlphaFold. Nature, 596(7873):583–589, August 2021.

[27] Rafael Rafailov, Archit Sharma, Eric Mitchell, Christopher D. Manning, Stefano Ermon, and Chelsea Finn. Direct Preference Optimization: Your Language Model is Secretly a Reward Model. Advances in Neural Information Processing Systems, 36:53728–53741, December 2023.   
[28] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. Attention is All you Need. In I. Guyon and U. V. Luxburg and S. Bengio and H. Wallach and R. Fergus and S. Vishwanathan and R. Garnett, editor, NeurIPS, pages 5998–6008. Curran Associates, Inc., 2017.   
[29] Chloe Hsu, Robert Verkuil, Jason Liu, Zeming Lin, Brian Hie, Tom Sercu, Adam Lerer, and Alexander Rives. Learning inverse folding from millions of predicted structures. In ICML, pages 8946–8970. PMLR, June 2022.   
[30] Cheng Tan, Zhangyang Gao, Jun Xia, Bozhen Hu, and Stan Z. Li. Global-Context Aware Generative Protein Design. In ICASSP, pages 1–5, June 2023.   
[31] Geraldene Munsamy, Ramiro Illanes-Vicioso, Silvia Funcillo, Ioanna T. Nakou, Sebastian Lindner, Gavin Ayres, Lesley S. Sheehan, Steven Moss, Ulrich Eckhard, Philipp Lorenz, and Noelia Ferruz. Conditional language models enable the efficient design of proficient enzymes, May 2024.   
[32] Milong Ren, Chungong Yu, Dongbo Bu, and Haicang Zhang. Accurate and robust protein sequence design with CarbonDesign. Nature Machine Intelligence, 6(5):536–547, May 2024.   
[33] Justas Dauparas, Gyu Rie Lee, Robert Pecoraro, Linna An, Ivan Anishchenko, Cameron Glasscock, and David Baker. Atomic context-conditioned protein sequence design using LigandMPNN. Nature Methods, 22(4):717–723, April 2025.   
[34] Mohammad Gheshlaghi Azar, Zhaohan Daniel Guo, Bilal Piot, Remi Munos, Mark Rowland, Michal Valko, and Daniele Calandriello. A General Theoretical Paradigm to Understand Learning from Human Preferences. In Proceedings of The 27th International Conference on Artificial Intelligence and Statistics, pages 4447–4455. PMLR, April 2024.   
[35] Tianqi Liu, Zhen Qin, Junru Wu, Jiaming Shen, Misha Khalman, Rishabh Joshi, Yao Zhao, Mohammad Saleh, Simon Baumgartner, Jialu Liu, Peter J. Liu, and Xuanhui Wang. LiPO: Listwise Preference Optimization through Learning-to-Rank, May 2024.   
[36] Yu Meng, Mengzhou Xia, and Danqi Chen. SimPO: Simple Preference Optimization with a Reference-Free Reward. In The Thirty-eighth Annual Conference on Neural Information Processing Systems, November 2024.   
[37] Ryan Park, Darren J. Hsu, C. Brian Roland, Maria Korshunova, Chen Tessler, Shie Mannor, Olivia Viessmann, and Bruno Trentini. Improving Inverse Folding for Peptide Design with Diversity-regularized Direct Preference Optimization, October 2024.   
[38] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, Amy Yang, Angela Fan, and et al. The Llama 3 Herd of Models, November 2024.   
[39] Helen M. Berman, John Westbrook, Zukang Feng, Gary Gilliland, T. N. Bhat, Helge Weissig, Ilya N. Shindyalov, and Philip E. Bourne. The Protein Data Bank. \*Nucleic Acids Research\*, 28(1):235–242, January 2000.   
[40] Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, Tim Green, Alexander Pritzel, Olaf Ronneberger, Lindsay Willmore, Andrew J. Ballard, Joshua Bambrick, Sebastian W. Bodenstein, David A. Evans, Chia-Chun Hung, Michael O'Neill, David Reiman, Kathryn Tunyasuvunakool, Zachary Wu, Akvilé Žemgulytė, Eirini Arvaniti, Charles Beattie, Ottavia Bertolli, Alex Bridgland, Alexey Cherepanov, Miles Congreve, Alexander I. Cowen-Rivers, Andrew Cowie, Michael Figurnov, Fabian B. Fuchs, Hannah Gladman, Rishub Jain, Yousuf A. Khan, Caroline M. R. Low, Kuba Perlin, Anna Potapenko, Pascal Savy, Sukhdeep Singh, Adrian Stecula, Ashok Thillaisundaram, Catherine Tong, Sergei Yakneen, Ellen D. Zhong, Michal Zielinski, Augustin Žídek, Victor Bapst, Pushmeet Kohli, Max Jaderberg, Demis Hassabis, and John M. Jumper. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, pages 1–3, May 2024.

[41] D. P. Kingma and L. J. Ba. Adam: A Method for Stochastic Optimization. In ICLR. Ithaca, NYArXiv, 2015.   
[42] Woody Ahern, Jason Yim, Doug Tischer, Saman Salike, Seth M. Woodbury, Donghyo Kim, Indrek Kalvet, Yakov Kipnis, Brian Coventry, Han Raut Altae-Tran, Magnus Bauer, Regina Barzilay, Tommi S. Jaakkola, Rohith Krishna, and David Baker. Atom level enzyme active site scaffolding using RFdiffusion2, April 2025.   
[43] Sayak Ray Chowdhury, Anush Kini, and Nagarajan Natarajan. Provably Robust DPO: Aligning Language Models with Noisy Feedback. In ICML, pages 42258–42274. PMLR, July 2024.   
[44] Tianqi Liu, Yao Zhao, Rishabh Joshi, Misha Khalman, Mohammad Saleh, Peter J. Liu, and Jialu Liu. Statistical Rejection Sampling Improves Preference Optimization. In ICLR, October 2023.   
[45] Kawin Ethayarajh, Winnie Xu, Niklas Muennighoff, Dan Jurafsky, and Douwe Kiela. Model Alignment as Prospect Theoretic Optimization. In ICML, pages 12634-12651. PMLR, July 2024.   
[46] Huayu Chen, Guande He, Lifan Yuan, Ganqu Cui, Hang Su, and Jun Zhu. Noise Contrastive Alignment of Language Models with Explicit Rewards. NeurIPS, 37:117784–117812, December 2024.   
[47] Yue Wu, Zhiqing Sun, Huizhuo Yuan, Kaixuan Ji, Yiming Yang, and Quanquan Gu. Self-Play Preference Optimization for Language Model Alignment. In ICLR, January 2025.

![](images/ab71be67219279e3c4e325b944d386baa6e47ec75470c730f8f04f9975989d6f.jpg)

<details>
<summary>scatter</summary>

| pLDDT | RMSD |
|-------|------|
| 30    | ~20  |
| 40    | ~18  |
| 50    | ~16  |
| 60    | ~14  |
| 70    | ~12  |
| 80    | ~10  |
| 90    | ~8   |
| 100   | ~6   |
</details>

Figure 6: Correlation between pLDDT and Cα RMSD of designed sequences from ResiDPO.

# A Appendix

# A.1 pLDDT is a good designability proxy.

Protein designability quantifies how well a designed sequence folds into a target structure. Common metrics for assessing designability rely on structural similarity between the predicted and target structures, such as root-mean-square deviation (RMSD). For instance, in experimental protein design, only sequences exhibiting low Cα RMSD are typically synthesized [4].

While RMSD is calculated per residue, its value is highly sensitive to protein alignment. Even minor changes in dihedral angles can disproportionately inflate RMSD, particularly for residues located distally. This sensitivity makes RMSD suboptimal as a local quality metric. The Local Distance Difference Test (LDDT) addresses this limitation by providing a superposition-free measure of local distance differences. Notably, the predicted LDDT (pLDDT) from AlphaFold2 has been shown to correlate well with RMSD (Fig. 6). Given this correlation and its capacity for per-residue assessment, we adopt pLDDT as a proxy for protein designability in this work.

# A.2 Analysis of pLDDT Distributions.

In the left panel of Fig. 7, we compare the pLDDT score distributions of all methods. Notably, ResiDPO shifts many of the lower-scoring models into the 80–90 range, creating a distinct peak in this region that largely drives its higher success rate. In the right panel, we report independent two-sample t-tests between ResiDPO and both LigandMPNN and DPO. Four asterisks ( $^{****}$ ) indicate p < 1e-4, demonstrating that the improvements achieved by ResiDPO are highly statistically significant.

# A.3 Analysis of PAE Distributions.

Figure 8 compares the Prediction Angle Error (PAE) distributions for three methods, where lower PAE values indicate better performance. While DPO reduces the occurrence of high PAE outcomes, it does not substantially increase the proportion of low PAE results. In contrast, ResiDPO exhibits superior generalization, leading to a significant improvement in low PAE results and a concurrent reduction in high PAE instances. Nevertheless, a considerable number of results still present high PAE values, underscoring the need for future research focused on more targeted PAE optimization.

![](images/3ae9a6456af946e491443e2e7955f3c2f4e1c42a1b08d648527cc832b66f5e75.jpg)

<details>
<summary>area</summary>

| pLDDT | LigandMPNN | DPO | ResiDPO |
|-------|------------|-----|---------|
| 30    | 0          | 0   | 0       |
| 40    | 500        | 200 | 100     |
| 50    | 1000       | 600 | 400     |
| 60    | 1300       | 1000| 800     |
| 70    | 1200       | 1200| 1200    |
| 80    | 1100       | 1500| 1800    |
| 90    | 800        | 1700| 2200    |
| 100   | 0          | 0   | 0       |
</details>

![](images/bce2a79879740782a9d4bb386550fb5947b2baec9bf8f02a867290d1abd55599.jpg)

<details>
<summary>boxplot</summary>

| Method     | pLDDT Value |
| ---------- | ----------- |
| LigandMPNN | 60          |
| LigandMPNN | 70          |
| DPO        | 75          |
| DPO        | 80          |
| ResiDPO    | 30          |
</details>

Figure 7: Comparison of the pLDDT distribution of predicted sequence from different methods on the enzyme design benchmark.

![](images/b41d189102d9eaa3689f138a26b3a83a2060cf366aee072ef416c3a99191d0d2.jpg)

<details>
<summary>bar_line</summary>

| PAE Range | LigandMPNN Frequency | DPO Frequency | Ours Frequency |
|-----------|----------------------|---------------|----------------|
| 4-5       | ~10                  | ~5            | ~10            |
| 5-6       | ~20                  | ~10           | ~20            |
| 6-7       | ~30                  | ~15           | ~30            |
| 7-8       | ~40                  | ~20           | ~40            |
| 8-9       | ~50                  | ~25           | ~50            |
| 9-10      | ~60                  | ~30           | ~60            |
| 10-11     | ~70                  | ~35           | ~70            |
| 11-12     | ~80                  | ~40           | ~80            |
| 12-13     | ~90                  | ~45           | ~90            |
| 13-14     | ~100                 | ~50           | ~100           |
| 14-15     | ~110                 | ~55           | ~110           |
| 15-16     | ~120                 | ~60           | ~120           |
| 16-17     | ~130                 | ~65           | ~130           |
| 17-18     | ~140                 | ~70           | ~140           |
| 18-19     | ~150                 | ~75           | ~150           |
| 19-20     | ~160                 | ~80           | ~160           |
| 20-21     | ~170                 | ~85           | ~170           |
| 21-22     | ~180                 | ~90           | ~180           |
| 22-23     | ~190                 | ~95           | ~190           |
| 23-24     | ~200                 | ~100          | ~200           |
| 24-25     | ~250                 | ~150          | ~250           |
| 25-26     | ~350                 | ~250          | ~350           |
| 26-27     | ~450                 | ~350          | ~450           |
| 27-28     | ~550                 | ~450          | ~550           |
| 28-29     | ~650                 | ~550          | ~650           |
| 29-30     | ~60                  | ~50           | ~60            |
</details>

![](images/7356918fdc17f0e00bd88f0d6050984be3b19c19665a7aaa8aabd46a16c68264.jpg)

<details>
<summary>boxplot</summary>

| Method     | Median | Lower Quartile | Upper Quartile |
| ---------- | ------ | -------------- | -------------- |
| LigandMPNN | 27.0   | 11.0           | 29.0           |
| DPO        | 26.5   | 4.0            | 28.5           |
| Ours       | 25.5   | 3.0            | 27.5           |
</details>

Figure 8: Comparison of the PAE distribution of predicted sequence from different methods on the binder design benchmark.

# A.4 Visualizing Design Accuracy: Case Studies

To qualitatively assess the structural fidelity of designs generated by various methods, we present two illustrative case studies from the enzyme (EC4) and binder (TrkA) design benchmarks. For each case, the target backbone (generated by RFDiffusion2 and RFDiffusion) is superimposed with the AlphaFold2-predicted structures of sequences designed by LigandMPNN, and fine-tuned ones with DPO and our proposed ResiDPO.

As depicted in Figure 9a, the enzyme designs from both LigandMPNN and DPO exhibit significant structural deviations. Specifically, sequences from these baseline methods result in disordered loop conformations within the catalytic pocket, leading to numerous steric clashes. In stark contrast, the ResiDPO-designed sequence accurately recapitulates the target backbone, folding with high precision into the desired catalytic architecture.

A similar outcome is observed in the binder design challenge (Figure 9b). LigandMPNN and DPO fail to produce viable binding candidates; the predicted structures of their designed sequences are disengaged from the target protein, indicating a loss of intended interaction. ResiDPO, however, successfully generates a sequence predicted to adopt the target conformation and maintain the crucial binding interface, underscoring its superior ability to enforce structural and functional constraints.

![](images/ec549919d6d6f825b460615f6b1e7b7b19b1170adb3e41df8b408bbaeddc7e15.jpg)

<details>
<summary>natural_image</summary>

3D protein structure visualization with ribbon models and labeled domains (RFDiffusion2, LigandMPNN, DPO, ResiDPO), no text or symbols present.
</details>

b   
![](images/141412d31afbb8567a87db214aa6acbd8ff6b8b20221c4df18b94a45b4945620.jpg)

<details>
<summary>text_image</summary>

Target
RFDiffusion2
LigandMPNN
DPO
ResiDPO
</details>

Figure 9: Comparative structural analysis of designed proteins. AlphaFold2 predictions of sequences designed by LigandMPNN, DPO, and ResiDPO for (a) an enzyme and (b) a protein binder, superimposed onto the designed backbone (grey). (a) ResiDPO (blue) achieves high backbone fidelity, accurately forming the catalytic pocket, while LigandMPNN (pink) and DPO (violet) designs exhibit disordered loops and steric clashes. (b) ResiDPO's binder design maintains the intended binding pose and interface with the target (orange), whereas LigandMPNN and DPO designs fail to bind, becoming dissociated from the target. These visualizations highlight ResiDPO's enhanced capability in generating sequences that precisely adhere to complex structural and functional requirements.

# A.5 Benchmark Details

To rigorously evaluate the performance of EnhancedMPNN against baseline models, we established two challenging de novo protein design benchmarks: enzyme design and binder design. These benchmarks were specifically constructed to assess "designability"—the capacity of a designed sequence to fold into its target structure with high fidelity.

# A.5.1 Enzyme Design Benchmark

The enzyme design benchmark utilizes five distinct catalytic motifs. These motifs were sourced from the Atomic Motif Ensemble (AME) dataset, as previously characterized in the RFDiffusion2 paper [42]. Each motif corresponds to an enzyme from a different top-level Enzyme Commission (EC) number classification. Specific details for each motif, including originating PDB ID, EC number, and constituent residues, are provided in Supplementary Tab. 2.

Following the RFDiffusion2 paper, we generated 1,000 backbone structures for each of the five selected catalytic motifs based on the motif atoms. For each of the 1,000 generated backbones, 8 protein sequences were designed using the Protein Sequence Design (PSD) models under evaluation (e.g., the baseline ligandMPNN and our proposed EnhancedMPNN). The amino acid identities of the catalytic motif residues were held fixed during sequence design, and the side-chain conformations of these fixed motif residues were provided as structural context to the PSD models. Cysteine residues were omitted from the vocabulary of possible amino acids, and others were sampled with a temperature of 0.1.

The designability of each generated sequence was assessed by predicting its structure using AlphaFold2 [26]. To accurately simulate de novo design evaluation, no Multiple Sequence Alignments (MSAs) or external structural templates were utilized during AlphaFold2 predictions. A design was classified as successful if its pLDDT > 80 and CαRMSD < 1.5Å.

# A.5.2 Binder Design Benchmark

The binder design benchmark was adapted from the protocols detailed in the original RFDiffusion study $[2]$ . This benchmark comprises five distinct protein targets against which binders are designed. Detailed information for each target protein, including PDB ID and relevant chain information, is provided in Supplementary Tab. 3.

For each of the five target proteins, 100 unique de novo binder backbone structures were generated de novo using RFDiffusion. The generation of these binder backbones was guided by predefined "hotspot" residues, which specify the desired interaction interface on the target protein. For each of the 100 generated binder backbones per target, 8 candidate sequences were designed using the PSD models with the target chain fixed. The temperature is set to 0.1.

Table 2: Motif information for the enzyme design benchmark. 

<table><tr><td>EC No.</td><td>Enzyme name</td><td>PDB ID</td><td>Motif Atoms</td><td>Ligands</td></tr><tr><td>EC1</td><td>UDP-glucose 6-dehydrogenase</td><td>1DLI</td><td>A118: [N, CA, C, CB]; A145: [N, CA]; A204: [NZ, CE, CD]; A208: [OD1, CG, CB, ND2]; A260: [SG, CB, CA]; A264: [OD1, CG, CB, OD2];</td><td>UDX, NAD</td></tr><tr><td>EC2</td><td>2-amino-4-hydroxy-6-hydroxymethyldihydropteridine diphosphokinase</td><td>1Q0N</td><td>A82: [NE, CD, CZ]; A92: [NH2, CZ, NE, NH1]; A95: [OD1, CG]; A97: [OD2, CG];</td><td>APC, PH2, MG</td></tr><tr><td>EC3</td><td>dCTP deaminase</td><td>1XS1</td><td>A124: [O, C]; A126: [O, C]; A138: [OE1, CD, CG, OE2]; C111: [N, CA, C, CB]; C115: [NH2, CZ, NE, NH1];</td><td>DUT</td></tr><tr><td>EC4</td><td>3-dehydroquinate dehydratase (type I)</td><td>1QFE</td><td>A86: [O, C, CA]; A143: [NE2, CD2, CE1, CG, ND1]; A170: [NZ, CE, CD];</td><td>DHS</td></tr><tr><td>EC5</td><td>delta 5-3-ketosteroid isomerase</td><td>1E3V</td><td>A16: [OH, CZ, CE1, CE2]; A40: [OD2, CG]; A100: [N, CA, C, CB]; A103: [OD2, CG];</td><td>DXC</td></tr></table>

Table 3: Target information of the binder design benchmark. 

<table><tr><td>Target</td><td>PDB ID</td><td>Hotspot</td></tr><tr><td>PD-L1</td><td>5O45</td><td>A56, A115, A123</td></tr><tr><td>IL7 Receptor subtype Alpha</td><td>3DI3</td><td>B58, B80, B139</td></tr><tr><td>Insulin Receptor</td><td>4ZXB</td><td>E64, E88, E96</td></tr><tr><td>TrkA Receptor</td><td>1WWW</td><td>X294, X296, X333</td></tr><tr><td>Influenza Hemagglutinin</td><td>5VLI</td><td>B521, B545, B552</td></tr></table>

Designed binder sequences were evaluated for their ability to fold correctly and bind to their respective targets using AlphaFold2 [26]. During this structural prediction step, the native structure of the target protein chain was provided as a template to AlphaFold2 to ensure its accurate representation in the complex. A binder design was considered successful if it satisfied all three of the following criteria: the binder sequence pLDDT > 80, inter-chain PAE < 10, and the overall Cα RMSD < 1Å.

Table 4: Comparison of ResiDPO with DPO variants on the validation set. 

<table><tr><td>Method</td><td>Seq. Recovery</td><td>pLDDT Acc.</td></tr><tr><td>LigandMPNN [33]</td><td>57.63</td><td>57.71</td></tr><tr><td>DPO [27]</td><td>57.03</td><td>62.11</td></tr><tr><td>Robust DPO [43]</td><td>56.96</td><td>62.56</td></tr><tr><td>RSO [44]</td><td>56.91</td><td>61.23</td></tr><tr><td>KTO [45]</td><td>57.03</td><td>61.23</td></tr><tr><td>NCA [46]</td><td>56.96</td><td>59.09</td></tr><tr><td>SPPO [47]</td><td>56.92</td><td>59.91</td></tr><tr><td>ResiDPO</td><td>55.56</td><td>66.08</td></tr></table>

![](images/2c2921bc5c79c5dd9a8e8f8db06acd5587109dd413f2567a301a3454560a9a40.jpg)

<details>
<summary>heatmap</summary>

Natural Backbones
| LigandMPNN | EnhancedMPNN (ResIDPO) | Confidence Score |
| :--- | :--- | :--- |
| A | A | 0.8 |
| C | C | 0.75 |
| D | D | 0.7 |
| E | E | 0.65 |
| F | F | 0.6 |
| G | G | 0.55 |
| H | H | 0.5 |
| I | I | 0.45 |
| K | K | 0.4 |
| L | L | 0.35 |
| M | M | 0.3 |
| N | N | 0.25 |
| P | P | 0.2 |
| Q | Q | 0.15 |
| R | R | 0.1 |
| S | S | 0.05 |
| T | T | 0.0 |
| V | V | 0.05 |
| W | W | 0.1 |
| Y | Y | 0.15 |
</details>

![](images/b9baff14a2477dcd431929c4cb095b6f157487dde293725526f0366125d09113.jpg)  
Figure 10: Confusion matrices showing residue substitutions induced by EnhancedMPNN on natural backbones (left) and designed enzyme backbones (right).

![](images/ef661e700480c40cf927b8570ac629c49621c57642a2e914750568c41e2061f4.jpg)

<details>
<summary>bar</summary>

| pLDDT Difference Range | Frequency |
| ---------------------- | --------- |
| 0 - 1                  | 30        |
| 1 - 2                  | 80        |
| 2 - 3                  | 350       |
| 3 - 4                  | 670       |
| 4 - 5                  | 930       |
| 5 - 6                  | 1110      |
| 6 - 7                  | 1160      |
| 7 - 8                  | 1070      |
| 8 - 9                  | 1120      |
| 9 - 10                 | 970       |
| 10 - 11                | 890       |
| 11 - 12                | 750       |
| 12 - 13                | 720       |
| 13 - 14                | 600       |
| 14 - 15                | 580       |
| 15 - 16                | 490       |
| 16 - 17                | 450       |
| 17 - 18                | 420       |
| 18 - 19                | 360       |
| 19 - 20                | 320       |
| 20 - 21                | 280       |
| 21 - 22                | 250       |
| 22 - 23                | 230       |
| 23 - 24                | 220       |
| 24 - 25                | 200       |
| 25 - 26                | 190       |
| 26 - 27                | 170       |
| 27 - 28                | 160       |
| 28 - 29                | 150       |
| 29 - 30                | 140       |
| 30 - 31                | 130       |
| 31 - 32                | 120       |
| 32 - 33                | 110       |
| 33 - 34                | 100       |
| 34 - 35                | 90        |
| 35 - 36                | 80        |
| 36 - 37                | 70        |
| 37 - 38                | 60        |
| 38 - 39                | 50        |
| 39 - 40                | 40        |
| 40 - 41                | 30        |
| Note: The actual frequencies may vary due to the random nature of the data generation. |            |
</details>

Figure 11: Distribution of pLDDT difference ( $\delta$ ) for the PDB-D training set. Most structures exhibit a pLDDT difference ranging from 5 to 15.