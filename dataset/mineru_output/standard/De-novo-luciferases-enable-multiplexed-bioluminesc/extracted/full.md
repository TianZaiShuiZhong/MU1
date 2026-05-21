# De novo luciferases enable multiplexed bioluminescence imaging

Graphical abstract   
![](images/e38d56bac371c7dc7417e6cdd148b203ad3ad48757b9b64d26353298f6f07c33.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["Al-powered de novo luciferase design"] --> B["Deep learning structure prediction"]
    B --> C["Mouse image with labeled regions L, L', O, O'"]
    style A fill:#f9f,stroke:#333
    style B fill:#ccf,stroke:#333
    style C fill:#cfc,stroke:#333
```
</details>

# Highlights

- Designing artificial luciferases with tailored properties   
- Thermostable and orthogonal to existing bioluminescent proteins   
- Acting as an efficient FRET donor due to the compact size   
- The expanded color variants enabled multiplexed imaging in cellulo and in vivo

# Authors

Julie Yi-Hsuan Chen, Qing Shi, Xue Peng, Jean de Dieu Habimana, James Wang, William Sobolewski, Andy Hsien-Wei Yeh

# Correspondence

hsyeh@ucsc.edu

# In brief

We utilized deep-learning-based protein design methodologies to sample both the sequence and conformational spaces of de novo-designed luciferases to create a new class of luciferase catalysts, the neoLux series, with superior properties over native luciferases. These features include robust folding, extreme thermostability, compact size, ATP independence, higher catalytic efficiency, and unique substrate orthogonality. In addition, we have designed highly efficient neoLux-fluorescent protein FRET fusions for excitation-free multiplexed luminescence imaging in cells and mice, potentially accelerating biological discovery.

![](images/daa66ca81474530113d34ccfe4e8ffe5ea56ec013ebbe5e86aefa1d00534f399.jpg)

![](images/047d23b8fb7eb4e2111fcb5ed7f40756259ffdb180ded451c81add3a44d25d72.jpg)

# Article

# De novo luciferases enable multiplexed bioluminescence imaging

Julie Yi-Hsuan Chen, $^{1,3}$ Qing Shi, $^{1,3}$ Xue Peng, $^{1}$ Jean de Dieu Habimana, $^{1}$ James Wang, $^{1}$ William Sobolewski, $^{1}$ and Andy Hsien-Wei Yeh $^{1,2,4,*}$

$^{1}$ Department of Biomolecular Engineering, University of California, Santa Cruz, Santa Cruz, CA, USA

$^{2}$ Genomics Institute, University of California, Santa Cruz, Santa Cruz, CA, USA

$^{3}$ These authors contributed equally

$^{4}$ Lead contact

\*Correspondence: hsyeh@ucsc.edu

https://doi.org/10.1016/j.chempr.2024.10.013

THE BIGGER PICTURE Bioluminescence technology offers highly sensitive and non-invasive imaging in living organisms without the need for external excitation. However, naturally occurring luciferases, the enzymes responsible for catalyzing light emission, constrained the full potential of luminescence technology for the past several decades due to their poor protein folding, large size, ATP dependency, and low efficiency. Herein, we break free from the evolutionary constraint by nature and create the next generation of luciferases through Al-powered de novo protein design, surpassing the capabilities of native luciferases. Our artificial designer luciferase catalysts enable genetic labeling across molecular, cellular, and individual levels in a multiplexing manner, using the same underlying technology. This advancement showcases the design of efficient enzymes from scratch in which our de novo luciferases will enable researchers to study complex biological phenomena effectively.

# SUMMARY

We leverage AI-powered de novo protein design to create a new generation of luciferase catalysts, termed the neoLux series, which exhibit superior properties over native luciferases. These features include compact size, robust stability, cofactor independence, efficient cellular expression, higher catalytic efficiency, and unique substrate orthogonality, marking a significant advancement beyond the limitations of native luciferases. Additionally, we computationally designed highly efficient neoLux-fluorescent protein Förster resonance energy transfer (FRET) fusions capable of simultaneous multi-parametric imaging in cellulo and in vivo. Our pioneering approach has created a unified luminescent toolkit to allow for multi-colored tracking of cancer heterogeneity in vivo, paving the way for complex biological discovery.

# INTRODUCTION

In the last three decades, the development of fluorescent protein (FP) families has brought a revolution in the way researchers study biological processes in living cells. $^{1,2}$ However, the dependency on external excitation for FPs introduces inherent drawbacks, such as phototoxicity and autofluorescence background, particularly limiting their in vivo application. Bioluminescence technologies, which rely on an enzyme-catalyzed (known as luciferase) chemiluminescent reaction of a chromophore substrate (known as luciferin) to emit photons without the need for external light sources, circumvent these limitations and offer several orders-of-magnitude-higher sensitivity than fluorescence for macro-scale imaging. $^{3}$

Despite the promise of bioluminescence technologies and several naturally occurring bioluminescence systems that have been identified and characterized, $^{4}$ the practical implementation of luciferases as general molecular probes has not progressed as much as FP toolkits because there is currently no one-size-fits-all luciferase: (1) firefly luciferase (FLuc) is widely used for in vivo imaging due to its yellow emission ( $\sim$ 560 nm) but is dim, large (61 kDa), and requires ATP/Mg $^{2+}$ to function $^{5}$ ; (2) Gaussia luciferase (GLuc) is orders-of-magnitude brighter than FLuc, but it is naturally secreted and contains five disulfide bonds, making it unsuitable for intracellular applications and prone to misfolding $^{6}$ ; and (3) engineered variants of Renilla luciferase (RLuc) and Oprophorus luciferase had been developed to enhance brightness and stability (e.g., RLuc8 $^{7}$ and NLuc $^{8}$ ) for laboratory use; however, their emission of blue light ( $\sim$ 450–480 nm) poses challenges in terms of in vivo sensitivity, and their capacity for multiplexed imaging is restricted due to low substrate specificity. $^{9}$ Overcoming all these challenges at once has proven to be difficult over the decades when attempting to engineer native luciferases through directed evolution. $^{10-12}$ This difficulty arises from the limited number of templates within nature's bioluminescence repertoire, $^{13}$ making it challenging to meet all the essential criteria as an ideal bioluminescent probe. Such luciferases must be efficient, small, stable, expressing well in cells, tunable for multi-color emissions, specific to one luciferin substrate, and functional without the need for cofactors.

By breaking free from the constraints of native luciferases, we previously harnessed deep-learning-based protein design approaches to create the first-ever de novo-designed luciferase, LuxSit, $^{14}$ and subsequently identified LuxSit-i with exceptional folding, stability, and comparable activity to naturally occurring RLuc. Here, we present the design of the second-generation de novo luciferases, the neoLux series, with over one order-of-magnitude-higher brightness while maintaining compact size (13.7 kDa), exceptional stability ( $T_{\text{m}} > 100^\circ\text{C}$ ), ATP independence, and high substrate specificity. Moreover, we computationally design neoLux-FP fusions to expand a rich palette of colors via highly efficient Förster resonance energy transfer (FRET) for multiplexed imaging in cellulo and in vivo. As both the luciferase enzymes and the luciferin substrate were artificially created, we pioneered a new form of bioluminescence light that extends beyond nature's bioluminescence.

Our designer bioluminescent toolkit opens up new frontiers, from high-resolution microscopy within cellular compartments to real-time monitoring of multiple biological processes in cells and simultaneous tracking of heterogeneous cell populations in vivo. By leveraging cutting-edge protein design algorithms, we are set out to drive a paradigm shift in the field of luminescence imaging, from conventional native luciferase engineering to the customized design of catalysts, and to bridge the gap between microscopic and macroscopic bioimaging through the same underlying luminescence technology.

# RESULTS

# Computational design of the second-generation de novo luciferases

In our preceding research, we utilized a deep-learning-based hallucination approach $^{14}$ to generate thousands of de novo protein scaffolds and crafted the internal pockets to host a hypothetical luciferase catalytic site for diphenylterazine (DTZ), $^{15}$ a synthetic luciferin. Experimental validation through site-saturation mutagenesis of LuxSit-i confirmed our designed catalytic Tyr-His and Asp-Arg dyads, and we also verified that substrate-binding pocket residues remained largely conserved. Given that the experimental study aligned very well with our computationally designed model, we hypothesized that luciferase activity could be preserved through the conservation of pocket geometry and critical substrate-enzyme interactions.

To validate the designability and diversify the sequence space of LuxSit-i, we fixed the amino acid identities in proximity to DTZ within the pocket and utilized a message-passing neural network (MPNN)-based, fixed-backbone protein sequence design method—ProteinMPNN $^{16}$ —to design the remaining protein sequence (Figure 1A). Of the 10,000 new amino acid sequences being generated, we predicted the structures with AlphaFold2 $^{17}$ and filtered candidates by the predicted local distance difference test score (pLDDT > 82), backbone Cα (<1.4 Å), and pocket Cβ (<1.3 Å) root-mean-square deviation (RMSD) relative to the input structure (the design model of LuxSit-i) to ensure that the newly designed sequences encode the same fold and pocket geometry of LuxSit-i.

To test our hypothesis, we selected 191 sequences, expressed them in E. coli, and measured their luciferase activity in the presence of DTZ. 134 out of 191 ( $\sim70\%$ ) exhibited luciferase activity above the background (Figure S1A). The top 20 designs with higher activity were chosen for scale-up expression and purification, where all 20 designs expressed successfully in E. coli. 16 out of 20 folded predominantly into monomers, as per size exclusion chromatography (SEC) analysis, whereas the other 4 designs displayed a mix of monomers, dimers, and soluble aggregates (Figure S1B; Table S1). These sequences, with only 48%–56% sequence identity compared with LuxSit-i (13.7% of which was kept fixed by design), signify our ability to explore diverse sequence spaces while preserving the same underlying structure and function (Figures S1C and S1D). This outcome further supports that the design model of LuxSit-i is highly confident and designable, with a clear sequence-structure relationship and structure-activity correlation that enable aggressive sequence design.

Next, we sought to sample the conformation space of loop regions, considering that enzyme activity is often sensitive to subtle changes in backbone conformation. $^{18}$ First, we predicted the flexible regions of LuxSit-i using ENCoM. $^{19}$ It was unsurprising to find that the overall fold of LuxSit-i is rigid, whereas loop regions exhibited some degree of flexibility (Figure S2A). Then, we used RoseTTAFold joint (RF $_{joint}$ ) inpainting $^{20,21}$ to remodel loops, performed sequence design with ProteinMPNN while the pocket residues were fixed, predicted the structures, and filtered based on pocket residue alignment (Figures 1A and S2B). Subsequently, we experimentally expressed and tested six designed sequences and identified two that exhibited over 10-fold higher activity than LuxSit-i. One of these designs showed a monodisperse and monomeric SEC trace (Figures S2C and S2D). We named this newly designed sequence neoLux1. Our approach showcases the successful implementation of computational protein design algorithms to explore both the sequence and conformation spaces for designing new luciferases with one order-of-magnitude improved activity.

# Improvement, characterization, and benchmarking of neoLux series

To investigate the transferability of mutations identified in our previous study to enhance luciferase activity, $^{14}$ we introduced those mutations combinatorially into the pocket of neoLux1. Through colony-based screening of a small combo library (216 diversity, Table S2), we obtained a V83L mutation in the pocket of neoLux1 with an additional 47% increased luciferase activity (Figure S2E), which is designated neoLux1.2, while most of the core residues remained the same as designed (Figure S2F). This approach demonstrates the synergy between computational sampling and empirical optimization to improve the overall brightness of our designer luciferases.

A   
![](images/17a50db0e88446dd4bebfb680c3c066f0f75924cfe2493a51006ba47a333fd8e.jpg)

<details>
<summary>chemical</summary>

Molecular assembly diagram showing protein-MPNN conversion to conformation space via RF_joint inpainting, with ~50% sequence identity annotation
</details>

B   
![](images/231d0cbb23ddfcd938891a2c01a1e82a24ef7e61e7ba4bef4693b7dfe0a7891e.jpg)

<details>
<summary>text_image</summary>

250-
150-
100-
75-
50-
37-
25-
20-
15-
10-
kDa
1 2 3 4 5 6
</details>

C   
![](images/d11ecd176ac231ac3c8b83d49a0308a0fa960ee850d93466554607c98ce2220f.jpg)

<details>
<summary>line</summary>

| Retention volume (mL) | Normalized absorbance |
| --------------------- | --------------------- |
| 6                     | 0.00                  |
| 8                     | 0.00                  |
| 10                    | 0.05                  |
| 12                    | 0.03                  |
| 14                    | 1.00                  |
| 16                    | 0.25                  |
| 18                    | 0.05                  |
| 20                    | 0.00                  |
</details>

D   
![](images/d31cad1782cccf910de523c1f7bfb695de1d1bd7ccdbf6d2ff5e6d462098d8e3.jpg)

<details>
<summary>line</summary>

| Concentration (µM) | neoLux1.2 | neoLux1 | LuxSit-i |
| ------------------ | --------- | ------- | -------- |
| 0                  | 0.0       | 0.0     | 0.0      |
| 5                  | 0.08      | 0.06    | 0.0      |
| 10                 | 0.12      | 0.10    | 0.0      |
| 15                 | 0.16      | 0.13    | 0.0      |
| 20                 | 0.20      | 0.15    | 0.0      |
| 25                 | 0.22      | 0.16    | 0.0      |
| 30                 | 0.24      | 0.17    | 0.0      |
| 35                 | 0.25      | 0.17    | 0.0      |
| 40                 | 0.26      | 0.17    | 0.0      |
| 45                 | 0.27      | 0.17    | 0.0      |
| 50                 | 0.28      | 0.17    | 0.0      |
</details>

E   
![](images/fe6322cd8d514ae86f55c7ee2474f012a94222df817946391703a7bb0205a365.jpg)

<details>
<summary>bar</summary>

| Cell Line | Normalized Luminescence (%) |
| --------- | --------------------------- |
| DTZ       | 100                         |
| bis-CTZ   | 5                           |
| CTZ       | 2                           |
| h-CTZ     | 1                           |
| f-CTZ     | 1                           |
| e-CTZ     | 2                           |
| v-CTZ     | 3                           |
| PP-CTZ    | 2                           |
| PP3-CTZ   | 2                           |
</details>

F

![](images/438f29d288460678ae8ee15ba22c6b5ab561965b8a6f8bf66cd4ffa41bac8933.jpg)

<details>
<summary>line</summary>

| Temperature treatment (°C) | neoLux1.2 | GLuc | NLuc | RLuc |
| -------------------------- | --------- | ---- | ---- | ---- |
| 30                         | 100       | 100  | 100  | 100  |
| 40                         | 100       | 95   | 100  | 85   |
| 50                         | 100       | 90   | 100  | 70   |
| 60                         | 100       | 85   | 95   | 55   |
| 70                         | 100       | 80   | 65   | 35   |
| 80                         | 100       | 75   | 25   | 15   |
| 90                         | 100       | 70   | 10   | 5    |
| 100                        | 85        | 35   | 5    | 5    |
</details>

G   
![](images/ea1d6049913d4ef39dfb9570c42c783f9abf8b5110f86281f9ed01296a1f5da1.jpg)

<details>
<summary>line</summary>

| Time (min) | neoLux1.2 | GLuc | NLuc | RLuc |
| ---------- | --------- | ---- | ---- | ---- |
| 0          | 100       | 100  | 100  | 100  |
| 10         | ~95       | ~85  | ~75  | ~60  |
| 20         | ~85       | ~60  | ~50  | ~30  |
| 30         | ~75       | ~40  | ~30  | ~15  |
| 40         | ~65       | ~20  | ~15  | ~10  |
| 50         | ~55       | ~10  | ~10  | ~8   |
| 60         | ~50       | ~5   | ~5   | ~5   |
</details>

Figure 1. Computational design and experimental characterization of the second-generation de novo luciferases

(A) Exploration of the designed sequence space using ProteinMPNN while preserving luciferase function by fixing residues close to the luciferin substrate, leading to new amino acid sequences that fold similarly to the input structure. Loop regions were remodeled using $RF_{joint}$ inpainting to further sample the conformation space of input structures.

(B) Coomassie-stained SDS-PAGE of purified recombinant luciferases. Lane 1: LuxSit-i; lane 2: neoLux1; lane 3: neoLux1.2; lane 4: NLuc; lane 5: RLuc; lane 6: GLuc.

(C) Size-exclusion chromatography analysis suggests monodispersed and monomeric folding properties of neoLux1.2. All absorbance values were scaled such that the maximum value was set to 1.0.

(D) Michaelis-Menten kinetics of LuxSit-i, neoLux1, and neoLux1.2 (enzyme concentration = 1 nM) with DTZ substrate titrations, indicating 10- to 15-fold improved photon flux over LuxSit-i.

(E) Normalized luciferase activity of neoLux1.2 in the presence of various luciferin substrates (25 $\mu$ M), highlighting its high specificity for DTZ. All signals were normalized to DTZ (100%).

(F) Normalized residual luciferase activity (%) for neoLux1.2 (cyan), GLuc (green), NLuc (blue), and RLuc (purple) after incubating at different temperatures for 1 h, highlighting the high thermostability of neoLux1.2. The midpoint temperatures ( $T_{m}$ ) represent the inflection point where luciferase activity reaches 50% of its maximum value (dotted line).

(G) Normalized emission kinetics of neoLux1.2 (cyan), GLuc (green), NLuc (blue), and RLuc (purple) in the presence of 1 nM enzyme and their respective luciferin substrates (50 $\mu$ M), illustrating the prolonged emission profile of neoLux1.2.

Data in (D, E, F, and G) presented as mean ± SEM (n = 3).

Table 1. Comparison of characteristics among de novo, engineered, and native luciferases 

<table><tr><td>Luciferase</td><td> $\lambda em (nm)$ </td><td> $Size^a (kDa)$ </td><td> $T_m (^\circ C)^b$ </td><td>Decay half-life  $T_{1/2} (min)^c$ </td><td> $K_m (\mu M)^d$ </td><td> $V_{max} (photon·s^{-1}·molecule^{-1})^d$ </td></tr><tr><td>LuxSit-i</td><td>480</td><td>13.9</td><td>&gt;100</td><td>141.0</td><td>2.3 (1.3–3.9)</td><td>0.016 (0.015–0.018)</td></tr><tr><td>neoLux1</td><td>480</td><td>13.7</td><td>&gt;100</td><td>51.1</td><td>6.3 (5.7–7.1)</td><td>0.18 (0.17–0.19)</td></tr><tr><td>neoLux1.2</td><td>480</td><td>13.7</td><td>&gt;100</td><td>43.8</td><td>8.2 (7.6–8.8)</td><td>0.27 (0.26–0.28)</td></tr><tr><td>RLuc</td><td>480</td><td>36.2</td><td>52</td><td>7.1</td><td>0.9 (0.5–1.5)</td><td>0.023 (0.02–0.03)</td></tr><tr><td>NLuc</td><td>450</td><td>19.1</td><td>66</td><td>12.6</td><td>1.7 (1.4–2.2)</td><td>5.3 (4.9–5.7)</td></tr><tr><td>GLuc</td><td>480</td><td>18.2</td><td>91</td><td>8.7</td><td>2.6 (1.3–5.0)</td><td>9.7 (8.0–12.0)</td></tr></table>

$^{a}$ Protein size without a His-tag.   
$^{b}$ The midpoint temperatures ( $T_{m}$ ) indicate the inflection point at which luciferase activity reaches half of its maximum value, calculated by Boltzmann sigmoidal fit function.   
$^{c}$ Calculated by one phase decay equation in the presence of 25 $\mu$ M substrates and 1 nM enzyme.   
$^{d}$ Using observable initial velocity to fit Michaelis-Menten equation (from Figures 1D and S3B; best fit value with 95% confidence interval [CI], n = 3).

Biochemically, both neoLux1 and neoLux1.2 are 13.7 kDa proteins (123 residues), the smallest among commonly used luciferases, which are 62%, 28%, and 25% smaller than RLuc, NLuc, and Gluc, respectively (Figure 1B; Table 1). Both are highly soluble and expressed well in E. coli, combined with monodispersed and monomeric folding as indicated by SEC analysis (Figures 1C and S3A). neoLux1 and neoLux1.2 exhibited \~10- and \~15-fold improvement in maximum brightness, respectively, compared with LuxSit-i, and both showed low micromolar $K_{m}$ values close to LuxSit-i (Figure 1D; Table 1), mirroring our strategy of conserving the residues within the pocket during the design process. Importantly, neoLux1.2 maintains the exquisite substrate specificity for DTZ (Figure 1E), unlike the promiscuous substrate recognition observed in native or engineered luciferases (Figure S3C). Here, we demonstrated the tailored design of such an orthogonal luciferase-luciferin pair with enhanced luciferase activity, which is ideal for producing a distinct signal for multiplexing assays or imaging purposes.

The principle of de novo protein design aims to find the lowest-energy sequences for their structures, $^{22}$ leading to proteins with notably high folding stability overall. $^{23}$ Circular dichroism (CD) analyses revealed that neoLux1.2 retains structural integrity even at 95°C and is capable of reversible refolding upon cooling to 25°C, whereas other native or engineered luciferases, such as RLuc, NLuc, and GLuc, irreversibly unfolded during temperature ramping (Figure S3D). Furthermore, neoLux1.2 maintained its activity across a broad range of temperatures and retained $\sim83\%$ activity even after exposure to 100°C for 1 h (Figure 1F), unlike RLuc, NLuc, and Gluc, which experienced a 50% reduction in activity at 52°C, 66°C, and 91°C, respectively (Table 1). These results collectively highlighted the exceptional thermostability of neoLux1.2, surpassing even GLuc, which features five covalently linked disulfide bonds for its high structural stability. $^{6}$

An overlooked aspect of luciferase functionality is the kinetics of signal decay. Although researchers often use light intensity as a proxy for luciferase expression in reporter assays for biological evaluation, $^{24}$ it is vital to recognize that the light intensity is a time-dependent decay process due to the consumption of luciferin substrate or irreversible modifications that permanently deactivate the catalytic center of luciferases. Given that RLuc, NLuc, and GLuc are inherently flash-type luciferases, their signal decay half-lives typically span several minutes (Figure 1G; Table 1). This can cause signal decay artifacts and inaccuracies when the experimental conditions are not carefully optimized, including instrumental setup (e.g., injector and well-to-well time delay), luciferase/luciferin concentrations, insufficient time point measurements, etc. By contrast, neoLux1.2 offers stable glow-type emission kinetics with an extended decay half-life (\~43 min) in a simple and commercially available Hepes buffered saline (HBS) (Figure 1G), making our probes ideal for high-throughput screening by obviating the need for injectors and minimizing the impact of signal decay artifacts.

Although the rapid emission kinetics of NLuc and GLuc might be explained by the higher catalytic turnover, RLuc also exhibited flash-type emission but with a much lower catalytic turnover (Table 1). This indicates that additional factors may affect the flash-type emission behavior of marine luciferases. Following treatment with luciferin substrates, our mass spectrometry analysis revealed the presence of heterogeneous +16 Da oxidation species with NLuc but not with neoLux1.2 (Figures S3E and S3F). This observation suggests that neoLux1.2 possesses a catalytic center of greater stability, and the rapid signal decay observed with NLuc does not solely stem from substrate depletion but also from covalent modifications that lead to enzyme deactivation, similar to the previous findings for GLuc. $^{25}$ Overall, our designer luciferase exhibits a balance between brightness and decay half-life in comparison with luciferases with high initial brightness but rapid decay. $^{26,27}$

# Designing efficient luciferase-FP fusions

In the pursuit of expanding the color repertoire of bioluminescent proteins to facilitate the monitoring of multiple biological events simultaneously, we reasoned that our compact de novo luciferases could serve as efficient energy donors in FRET systems paired with FPs. According to the FRET equation (Figure 2A), FRET efficiency is inversely proportional to the sixth power of the distance between the donor and acceptor. To sample this crucial factor, the distance (r), we utilized AlphaFold2 $^{17}$ to predict the structure of neoLux1.2-FP fusion proteins (Figure 2A), trimming one residue at a time from the N terminus of the FPs until further deletion started disrupting the folding of either domain.

A   
![](images/efde8eef1026fcab8ed7e18df0dc5b43a40fbbe74c4e8f5a697dc3742aebe531.jpg)

<details>
<summary>text_image</summary>

NeoLux
(donor)
FPs
(acceptor)
+
Structure
prediction
✓ Minimized distance (r)
✓ Structural integrity
FRETefficiency = 1/(1+(r/R₀)⁶)
R₀⁶ ∝ Φ·j·κ²·n⁻⁴
</details>

B

![](images/8950855afb2e1f09de4db026dd42198d96b5c6376a56a4055cf35b1aff20b969.jpg)

<details>
<summary>text_image</summary>

neoLux1.2
luxNeon
luxGold
luxKOk
luxOFP
luxKate
</details>

C   
![](images/17e39ad43e25a3a4e127c8509a595408daed091c038fa2d89f8cb08449b22e05.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | neoLux1.2 | luxNeon | luxGold | luxKOk | luxOFP | luxKate |
| --------------- | --------- | ------- | ------- | ------ | ------ | ------- |
| 350             | 0         | 0       | 0       | 0      | 0      | 0       |
| 400             | 0         | 0       | 0       | 0      | 0      | 0       |
| 450             | 100       | 0       | 0       | 0      | 0      | 0       |
| 500             | 95        | 100     | 100     | 10     | 10     | 25      |
| 550             | 70        | 80      | 95      | 30     | 95     | 10      |
| 600             | 30        | 40      | 60      | 60     | 80     | 100     |
| 650             | 10        | 20      | 30      | 40     | 60     | 95      |
| 700             | 0         | 5       | 10      | 20     | 30     | 60      |
| 750             | 0         | 0       | 0       | 5      | 10     | 20      |
</details>

D   
![](images/df0d11a25676c649104e6a81d94b21ec015518eef13b55047808224b512231c8.jpg)

<details>
<summary>text_image</summary>

500-530	515-550	571-596	605-630	650-680
luxNeon
luxGold
luxKOk
luxOFP
luxKate
Antares2
</details>

E   
![](images/59f5140cdbb30d57e3f2c7ccaaeeaca98d6d7222d708d08c9ab97ca5a4cbf15a.jpg)

<details>
<summary>text_image</summary>

DTZ
Excitation-free
mito-luxNeon
H2B-luxOFP
Lyn-luxGold
Merged
</details>

Figure 2. The design of neoLux-based FRET pairs for multiplexed imaging

(A) AlphaFold2 structure prediction can predict the distances between the FRET donor and acceptor, ensuring the integrity of fusion protein folding while identifying the minimal distances between neoLux and the fluorescent proteins (FPs). Quantum yields ( $\Phi$ ), spectra overlap (j), orientation factor ( $\kappa$ ), and refraction index (n) contribute to the Förster distance ( $R_{0}$ ). The FRET efficiency is majorly influenced by the distance (r) between the donor and acceptor, following an exponent of six.

(B) Photograph captured with a Canon 5D camera showcased distinct emissions from neoLux1.2, luxNeon, luxGold, luxKOk, luxOFP, and luxKate (tubes from left to right).

(C) Normalized emission spectra for neoLux1.2, luxNeon, luxGold, luxKOk, luxOFP, and luxKate in the presence of DTZ, indicating high FRET efficiencies.

(D) Luminescence microscopic images of HeLa cells expressing luxNeon, luxGold, luxKOk, luxOFP, luxKate, or Antares2 (top to bottom) under various filter channels.

(E) Excitation-free multiplexed luminescence image of subcellular structures using luxNeon for mitochondria (mito), luxGold for plasma membrane (Lyn), and luxOFP for nucleus (H2B) localizations. Signals were resolved using linear unmixing. Scale bar, 10 $\mu$ m.

We calculated the distances between neoLux1.2 (FRET donor) and FPs (FRET acceptor) of these predicted fusion protein structures and found that the analysis can suggest suitable truncation

lengths that find the minimal distance between the FRET donor and acceptor while preserving the overall structural integrity of the fusion proteins (Figure S4A).

Table 2. Comparison of photophysical properties of various luciferase-FP fusions 

<table><tr><td>Luciferase-FP fusion</td><td>FRET donor  $\lambda_{em}$  (nm)</td><td>FRET acceptor  $\lambda_{em}$  (nm)</td><td>FRET efficiency (%)a</td><td>Size (kDa)b</td><td> $\lambda_{em}$  FWHM (nm)c</td><td>Decay half-life  $T_{1/2}$  (min)d</td><td> $K_m$  ( $\mu M$ )e</td><td> $V_{max}$  (photon·s-1·molecule-1)e,f</td></tr><tr><td>luxNeon</td><td>478</td><td>518</td><td>98</td><td>39.3</td><td>30</td><td>50.3</td><td>7.4 (6.4–8.6)</td><td>2.058 (1.958–2.166)</td></tr><tr><td>luxGold</td><td>478</td><td>530</td><td>96</td><td>39.6</td><td>32</td><td>36.3</td><td>2.3 (1.9–2.8)</td><td>0.799 (0.747–0.841)</td></tr><tr><td>luxKOk</td><td>476</td><td>562</td><td>98</td><td>37.4</td><td>36</td><td>31.2</td><td>3.1 (2.8–3.4)</td><td>0.769 (0.747–0.791)</td></tr><tr><td>luxOFP</td><td>482</td><td>588</td><td>91</td><td>39.1</td><td>80</td><td>26.4</td><td>3.3 (2.9–3.7)</td><td>0.395 (0.382–0.408)</td></tr><tr><td>luxKate</td><td>482</td><td>638</td><td>81</td><td>38.9</td><td>72</td><td>39.9</td><td>6.1 (5.6–7.1)</td><td>0.244 (0.235–0.253)</td></tr><tr><td>Antares2</td><td>498</td><td>582</td><td>65</td><td>70.5</td><td>90</td><td>8.3</td><td>8.7 (7.3–10.3)</td><td>10.48 (9.97–11.02)</td></tr><tr><td>ReNL</td><td>450</td><td>582</td><td>65</td><td>71.8</td><td>60</td><td>9.1</td><td>3.1 (2.6–3.6)</td><td>2.348 (2.22–2.48)</td></tr><tr><td>Nanolantern</td><td>480</td><td>528</td><td>94</td><td>61.6</td><td>32</td><td>13.7</td><td>0.8 (0.5–1.2)</td><td>0.226 (0.218–0.224)</td></tr></table>

${}^{a}$ Calculated by acceptor ${\lambda }_{\mathrm{{em}}} \pm  4\mathrm{\;{nm}}$ signal/(donor ${\lambda }_{\mathrm{{em}}} \pm  4\mathrm{\;{nm}}$ signal + acceptor ${\lambda }_{\mathrm{{em}}} \pm  4\mathrm{\;{nm}}$ signal) \* 100%.   
$^{b}$ Protein size without a His-tag.   
$^{c}$ Full width at half maximum. neoLux1.2 emission has an 86-nm FWHM.   
$^{d}$ Calculated by one phase decay equation in the presence of 25 μM substrates and 1 nM enzyme.   
${}^{\mathrm{e}}$ Using observable initial velocity to fit Michaelis-Menten equation (best fit value with 95% CI, $n = 3$ ).   
$^{f}$ Did not consider PMT sensitivity at different wavelengths.

After surveying the FPbase with the extensive repertoire of FPs, $^{28}$ we selected mNeonGreen, $^{29}$ mGold, $^{30}$ mKOk, $^{31}$ CyOFP1, $^{32}$ and mKate2 $^{33}$ as the FRET acceptors based on their absorption spectra, quantum yields, and emission wavelengths. Per our prediction results (Figure S4B), we constructed and screened strategic linker libraries to fine-tune the orientation factor ( $\kappa^{2}$ ) for each FP (Figure S4C). The screening process resulted in the identification of five FRET pairs (Figures 2B and 2C)—lux-Neon, luxGold, luxKOk, luxOFP, and luxKate—with efficiencies surpassing previously reported pairs using native or engineered luciferases. $^{15,34,35}$ For instance (summarized in Table 2), luxOFP emits at 588 nm, similar to Antares2 (CyOFP-teLuc-CyOFP fusion) $^{15}$ and ReNL (tdTomato-NLuc fusion), $^{35}$ but achieved a much higher energy transfer efficiency (91%) than Antares2 and ReNL (65%, Figure S4D). Additionally, the size of luxOFP is 45% smaller than that of Antares2 and ReNL (Figure S4E; Table 2). From our biochemical evaluation, we observed that all FRET pairs are brighter than or equivalent to neoLux1.2 itself (Figure S4F), potentially due to the improved quantum yields via FRET. Moreover, all of our FRET pairs maintain similar $K_{m}$ values and signal decay half-lives compared with neoLux1.2 (Figure S4G), indicating that the FRET fusions did not disrupt either the FP folding (Figure S4H) or the luciferase activity (Table 2). In brief, our strategy, aided by structural prediction, circumvents the need for extensive library screening and yields significantly more efficient FRET pairs, which is especially pronounced in the far-red spectral range (e.g., 81% efficiency and $\lambda_{em} = 635$ nm for luxKate), where energy transfer efficiencies have historically been suboptimal with native or engineered luciferases. $^{36}$

# Efficient FRET pairs enable multiplexed cellular imaging

As our FRET pairs retain the same photophysical characteristics as the original FPs, users can perform microscopic imaging under either traditional fluorescence or excitation-free luminescence modalities. Unmixing multiple luminescence signals should be, in principle, simpler than fluorescence due to the absence of excitation spectral bleed-through under luminescence imaging mode. $^{37}$ Given the narrower emission spectra of our FRET pairs (Table 2), we reasoned that we could differentiate multiple luminescent signals using standard optical filters. To assess the multiplexing capabilities of our probes, we expressed these designer FRET pairs in HeLa cells and successfully acquired live-cell imaging at single-cell resolution (Figure 2D). Due to their high FRET efficiencies, each emission can be effectively separated using conventional filters. By contrast, Antares2, with lower FRET efficiency, exhibited severe crosstalk between each channel (Figure 2D), which limits its multiplexing capability. Moreover, even though the spectral separation from luxNeon and luxGold is only 12 nm, we showed that the lux-Neon/luxGold/luxOFP combination can still enable the labeling of multiple sub-cellular organelles within the same cell after spectral unmixing (Figure 2E), offering a new dual-modality bioluminescent toolkit for monitoring complex cellular dynamics without phototoxicity and photobleaching. Notably, although luxNeon and luxOFP showed \~5- and \~25-fold lower $V_{max}$ than Antares2 at the purified protein level (Table 2), luxNeon-expressing cells exhibited higher signal-to-noise ratio under the

![](images/aff12170faf9b7ece5f67996fe3531a15c783c9696c7fe98c762f3f9b909888f.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["Reference plasmid"] --> B["Reporter plasmid 1"]
    A --> C["Reporter plasmid 2"]
    B --> D["Co-transfection"]
    C --> D
    D --> E["+ inducer/ inhibitor"]
    E --> F["+ inducer/ inhibitor"]
    F --> G["Intact cells"]
    G --> H["Real-time live cell assay (panel E)"]
    
    I["One ratiometric"] --> J["luxNeon signal from 508/20 nm filter"]
    I --> K["Luminescence"]
    I --> L["Filter set: 508 620 ref."]
    
    M["Two ratiometric"] --> N["luxGold signal from 540/25nm filter"]
    M --> O["Luminescence"]
    M --> P["Filter set: 508 540 620 ref."]
    
    Q["Simultaneous dual luciferase assay (panel B)"] --> R["+ inducer/ inhibitor"]
    R --> S["+ inducer/ inhibitor"]
    S --> T["Real-time live cell assay (panel E)"]
    
    U["Simultaneous triple luciferase assay (panel D)"] --> V["+ two inducers"]
    V --> W["(-) inducer"]
```
</details>

![](images/255cbafd66338323da46491b4c1b18986113ac3a79a93e39b09959559c67f3c3.jpg)

<details>
<summary>line</summary>

| Cell number | Cell type | Plasmid quantity (10 ng) | Plasmid quantity (50 ng) | Plasmid quantity (100 ng) | Transfection reagents (10 ng) | Transfection reagents (50 ng) | Transfection reagents (100 ng) |
| ----------- | --------- | ------------------------ | ------------------------ | ------------------------- | ----------------------------- | ----------------------------- | ------------------------------ |
| 2.5 x 10^4  | HeLa      | ~3.5x10^5                | ~2.5x10^5                | ~1.5x10^5                 | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | B16-F10   | ~3.0x10^5                | ~2.0x10^5                | ~1.0x10^5                 | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | HEK293T   | ~2.5x10^5                | ~1.5x10^5                | ~5x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 1.25 x 10^4 | HeLa      | ~3.0x10^5                | ~2.5x10^5                | ~1.5x10^5                 | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 1.25 x 10^4 | B16-F10   | ~2.5x10^5                | ~2.0x10^5                | ~7x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 1.25 x 10^4 | HEK293T   | ~2.0x10^5                | ~1.5x10^5                | ~3x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 0.625 x 10^4| HeLa      | ~3.5x10^5                | ~2.5x10^5                | ~1.5x10^5                 | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 0.625 x 10^4| B16-F10   | ~3.0x10^5                | ~2.0x10^5                | ~7x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 0.625 x 10^4| HEK293T   | ~2.5x10^5                | ~1.5x10^5                | ~3x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | HeLa      | ~3.5x10^5                | ~2.5x10^5                | ~1.5x10^5                 | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | B18-F10   | ~3.0x10^5                | ~2.0x10^5                | ~7x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | HEK293T   | ~2.5x10^5                | ~1.5x10^5                | ~3x10^4                   | ~1.5x10^6                     | ~1.5x10^6                     | ~1.5x10^6                      |
| 2.5 x 10^4  | HeLa      | ~3.0x10^5                | ~2.5x10^5                | ~8x7/4                    | ~1.5x8/4                      | ~8/4                          | ~8/4                           |
| 2.5 x 10^4  | B16-F10   | ~3.2x10^5                | ~2.7x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.5 x 10^4  | HEK293T   | ~2.8x7/4                 | ~2.2x7/4                  | ~3x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | HeLa      | ~3.2x7/4                 | ~2.7x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | B16-F10   | ~3.3x7/4                 | ~2.8x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | HEK293T   | ~2.9x7/4                 | ~2.3x7/4                  | ~3x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | HeLa      | ~3.3x7/4                 | ~2.9x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | B16-F10   | ~3.4x7/4                 | ~3.0x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 2.8 x 10^4  | HEK293T   | ~2.9x7/4                 | ~2.4x7/4                  | ~3x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 3.2 x 10^4  | HeLa      | ~3.4x7/4                 | ~3.2x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 3.2 x 10^4  | B16-F10   | ~3.3x7/4                 | ~3.3x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 3.2 x 10^4  | HEK293T   | ~2.9x7/4                 | ~2.9x7/4                  | ~3x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 3.2 x 10^4  | HeLa      | ~3.3x7/4                 | ~3.3x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
| 3.2 x 10^4  | B16-F10   | ~3.3x7/4                 | ~3.3x7/4                  | ~7x7/4                    | ~8/4                          | ~8/4                          | ~8/4                           |
|
| 3.2 x 10^4  | HEK293T   | ~2.9x7/4                 | ~2.9x7/4                  | ~3x7/4                    | ~8/4                          | ~8/4                          | (~8/4)                         |
| 3.2 x 10*3  | HeLa      | -                        | -                        | -                         | -                             | -                             |
| 3.2 x 10*3  | B16-F10   | -                        | -                        | -                         | -                             | -                             |
| 3.2 x 10*3  | HEK293T   | -                        | -                        | -                         | -                             | -                             |
| 3.2 x 10*3  | HeLa      | -                        | -                       <fcel>-                         (repeated)           -          -              -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -            -             |
| 3.2 x 10*3  | HeLa      + B16-F1O (repeated) / HeK293T (repeated) / PEI (repeated) / Lipofectamine (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine(repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (repeated) / Lipofectamine (repeated) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofectamine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofectamine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofectamine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofectamine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofectamine) / GuFGENE (e.g., FGFGENE, Lipofactine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofactamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofactamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofactamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE, Lipofactamine, Lipofactine, etc.) / GuFGENE (e.g., FGFGENE
</details>

![](images/3eec53aa3004dacc3f26c61ae18199d017674c3887242a65b6a476fc44ee54dd.jpg)

<details>
<summary>line</summary>

| TGF-β/activin signaling (EC50 4.1 ng/mL) | AP1 signaling (EC50 12.6 nM) | Wnt signaling (EC50 0.011 M) | cAMP-PKA signaling (EC50 0.96 µM) | TNFκB signaling (EC50 1.6 ng/mL) |
| ---------------------------------------- | ----------------------------- | ---------------------------- | ---------------------------------- | -------------------------------- |
| -3                                       | 1                             | 0                            | 0                                  | 0                                |
| -2                                       | 1                             | 0                            | 0                                  | 0                                |
| -1                                       | 1                             | 0                            | 0                                  | 0                                |
| 0                                        | 1                             | 0                            | 0                                  | 0                                |
| 1                                        | 2                             | 10                           | 20                                 | 20                               |
| 2                                        | 3                             | 20                           | 40                                 | 40                               |
| 3                                        | 3                             | 30                           | 60                                 | 60                               |
</details>

![](images/f1ee3d68f1388424864e86a5e9e805a8622a6e319378e42e9faec5c62634e132.jpg)

<details>
<summary>bar_line</summary>

| FSK / TNFα | Condition | Unmixed 508/620 ratio (NFκB signaling) | Unmixed 540/620 ratio (cAMP-PKA signaling) |
| ---------- | --------- | -------------------------------------- | ------------------------------------------ |
| -          | -         | ~1.3                                   | ~0.1                                       |
| -          | +         | ~4.0                                   | ~0.1                                       |
| +          | -         | ~0.7                                   | ~0.1                                       |
| +          | +         | ~4.0                                   | ~0.1                                       |
| +          | +         | ~4.0                                   | ~3.3                                       |
</details>

(legend on next page)

500- to 530-nm channel, and luxOFP-expressing cells showed comparable signal-to-noise ratio under the 571- to 596-nm channel relative to cells expressing Antares2 (Figure S5), likely due to better cellular expression and folding of our FRET probes in human cells.

# Efficient FRET pairs enable real-time dual- and triple-luciferase bioassay

Luciferase assay is widely used as a reporter in molecular biology for monitoring gene expression. $^{38,39}$ Traditionally, one luciferase gene (typically from the firefly or Renilla) is used as the experimental reporter and the other as an internal control in dual-luciferase assays. Due to the intrinsic differences in light generation mechanisms of FLuc and RLuc, the conventional dual-luciferase assay involves the stepwise addition of two luciferin substrates and quenching procedures, which increases the experimental workload and introduces variability between measurements.

Our FRET pairs enhance and expand luciferase assay configurations, as these efficient FRET pairs emit distinct signals that can be readily separated using optical filters. Here, we showed that our FRET pairs enable the simultaneous acquisition of both reporter (luxNeon or luxGold) and reference (luxOFP) signals in dual-luciferase assays (Figure 3A) without cumbersome stop-and-go procedures. Because our probes utilize the same DTZ luciferin substrate, discrepancies arising from using two different luciferase systems—such as varied signal intensity, buffer conditions, and emission kinetics—can be avoided. $^{40}$ The integration of our FRET pairs in reporter assays allows the measuring of ratiometric signals, which also helps circumvent artifacts associated with time-sensitive decay. $^{41}$ We demonstrated that this assay format can reduce experimental variables from varied cell numbers, cell types, plasmid amounts, and transfection efficiency, which enhanced the reliability and consistency of the data obtained from luciferase reporter assays (Figure 3B).

Furthermore, after constructing plasmids with our designer bioluminescent reporters downstream of commonly used regulatory promoters (Table S3), we observed dose-dependent expression curves in which the response curves $EC_{50}$ values were similar to commercialized luciferase kits (Figure 3C). Because the signals from luxNeon and luxGold can be spectrally unmixed using 508/20- and 540/25-nm filters (Figure S6A), we further expanded the assay's capabilities to a triple-luciferase assay format. This allows for the concurrent quantification of two cellular pathways alongside an internal reference in which we successfully quantified the activation of cAMP-PKA and nuclear factor $\kappa B$ (NF- $\kappa B$ ) pathways from the same transfected HEK293 cells through spectrally unmixable triple-luciferase assay format (Figure 3D).

Additionally, the cell-permeable nature of the DTZ substrate $^{15,42}$ enables continuous monitoring of gene expression in live cells, providing time course information that traditional lysis-based endpoint assays cannot convey. For instance, we showed a recording of dynamic changes in the cAMP-PKA signaling with PEST-tagged luxNeon (as the reporter with increased degradation) and CMV-luxOFP (as the reference). The pathway activation was observed over extended durations after the addition of forskolin (FSK), and the luciferase level dropped after treatment with KG-501, $^{43}$ an inhibitor that disrupts the cAMP response element binding protein (CREB) and binding protein (CBP) complex formation (Figure 3E). Overall, the expanded flexibility and multiplexing capacity provided by our luminescence technology pave the way for sophisticated experimental designs and provide opportunities for deeper exploration into cellular mechanisms.

# Efficient FRET pairs enable multiplexed in vivo imaging

Current bioluminescence tools are predominantly employed for tracking a single parameter in vivo. Achieving multiplexed imaging in vivo poses a significant challenge, often requiring either sequential delivery of different substrates $^{37}$ or the use of two luciferases with spectrally distinct outputs. $^{44}$ Notably, all current dual-luciferase in vivo imaging studies rely on at least one ATP-dependent luciferase. $^{45-47}$ Yet, the inherent differences in the mechanisms of light emission of different luciferases and

# Figure 3. Designer luminescent probes facilitate reliable, versatile, and multiplexed luciferase bioassays

(A) This schematic diagram outlines the experimental setup for simultaneously assessing multiple transcriptionally responsive luciferases in a single assay using the same luciferin substrate, DTZ. HEK293 cells were co-transfected with plasmids encoding transcriptionally responsive luxNeon and/or luxGold as the reporters, along with a reference plasmid driven by a constitutive CMV promoter encoding luxOFP. The luxOFP signal, captured through a 620/40-nm filter, served as an internal reference to normalize variations across experiments. Upon addition of inducer 1, luxNeon transcription is activated, with its signal detected via a 508/20-nm filter to calculate the first ratiometric signal (508/620 ratio). Similarly, inducer 2 triggers luxGold expression, with its signal acquired via a 540/25-nm filter to derive the second ratiometric signal (540/620 ratio). This setup enabled flexible and simultaneous measurement of dual- and triple-luciferase activities in cell assays.   
(B) Signals from luxNeon and luxOFP can be simultaneously acquired in two channels (508/20 and 620/40 nm) to calculate ratiometric readouts, ensuring reproducible and reliable bioassays. The incorporation of luxOFP reference eliminated the effect of various experimental factors, such as cell numbers, cell types, transfection efficiency, plasmid quantity, and time-sensitive decay artifacts.   
(C) Our designer luciferases work broadly in reporting different commonly used response elements, including transforming growth factor $\beta$ (TGF- $\beta$ )/activin, Activator protein 1 (AP1), Wnt, cyclic adenosine monophosphate-dependent protein kinase A (cAMP-PKA), and NF- $\kappa$ B signaling pathways (from left to right).   
(D) Triple-luciferase assay enabled simultaneous monitoring of three signals (from 508/20-, 540/25-, and 620/40-nm channels): two stands for the activities of labeled pathways by incorporating specific NF- $\kappa$ B and cAMP-PKA regulatory elements into the upstream of luxNeon and luxGold, along with luxOFP as the internal reference under a constitutive CMV promoter. This enables two simultaneous and ratiometric measurements for spectral unmixing. The unmixed ratios show the individual (FSK or TNF- $\alpha$ ) and combined (FSK + TNF- $\alpha$ ) effects of these treatments on the respective signaling pathways.   
(E) Time-lapse live-cell assays enable kinetic measurements of luciferase levels to investigate the activation of the cAMP-PKA pathway, facilitating the study of dynamic transcriptional responses over time in the same sample. The first arrow indicated the addition of 100 $\mu$ M forskolin, which induced the luciferase expression after 2–4 h. The second arrow indicates the addition of 25 $\mu$ M KG-501 inhibitor, which blocks CREB signaling rapidly within 30 min. All cell assays were done in biological triplicate (n = 3) and data presented as mean ± SEM.

A   
![](images/706d902ed9054ebb5ab1feb6332b84ac3f142f9ec23541e3937a9bce05daaf6b.jpg)

<details>
<summary>text_image</summary>

substrate-unmixed
Nanolantern
CTZ
i.v.
luxNeon
Nanolantern
DTZ
luxGolD
luxOFP
i.v.
</details>

![](images/6a5647908c17b489030cf3c674a2090f69b36f43c5c8f4b3334c509cc932fa0d.jpg)

<details>
<summary>text_image</summary>

spectral-unmixed
luxNeon
520
luxGold
570
luxOFP
620
composite
</details>

B   
![](images/ceb07deb26fe9f7e38c240defbdfaebcd26f9d4466abd940742ace75b2517133.jpg)

<details>
<summary>text_image</summary>

spectral-unmixed
luxNeon
520
luxKOk
570
luxOFP
670
composite
spectral-unmixed
luxNeon
520
luxOFP
570
luxKate
670
composite
</details>

C   
![](images/5d7332861a26bbf46597a78f5b63daa9016dd831055dbe697aa3d315511c48c7.jpg)

<details>
<summary>text_image</summary>

luxNeon
luxOFP
luxKate
Mixed %
spectral-unmixed
composite
520 570 670
</details>

D   
![](images/d725cc76b7f267f7077b5c2895bdb49343a16d9e7499c14fcd9b39d3ed7f50ce.jpg)

<details>
<summary>text_image</summary>

spectral-unmixed
520
570
670
composite
</details>

E   
![](images/08917725dc238f8171ee53b4909e8b08ee41baf4bbe59a78f43ef685d0fc156f.jpg)

<details>
<summary>line</summary>

| Tumor | Time (s) | LuxNeon (Unmixed pixel intensity) | LuxOFP (Unmixed pixel intensity) | LuxKate (Unmixed pixel intensity) |
|-------|----------|-----------------------------------|----------------------------------|----------------------------------|
| Tumor 1 | 0 | 0 | 0 | 0 |
| Tumor 1 | 3 | ~0 | ~0 | ~0 |
| Tumor 1 | 6 | ~0 | ~0 | ~0 |
| Tumor 1 | 9 | ~1.0e6 | ~4.0e5 | ~2.0e5 |
| Tumor 1 | 12 | ~1.7e6 | ~6.0e5 | ~4.0e5 |
| Tumor 1 | 15 | ~2.0e6 | ~7.0e5 | ~5.0e5 |
| Tumor 2 | 0 | 0 | 0 | 0 |
| Tumor 2 | 3 | ~0 | ~0 | ~0 |
| Tumor 2 | 6 | ~1.0e6 | ~2.0e5 | ~6.0e5 |
| Tumor 2 | 9 | ~1.7e6 | ~3.0e5 | ~1.0e6 |
| Tumor 2 | 12 | ~2.0e6 | ~3.5e5 | ~1.2e6 |
| Tumor 2 | 15 | ~2.1e6 | ~4.0e5 | ~1.3e6 |
</details>

F   
![](images/7f2c8e84eed5ba1e09d4ca81fdf271ce7a5ceb004b8bb0f14a0e1e957c3823e6.jpg)

<details>
<summary>line</summary>

| Cell Line | LuxNeon (Tumor 3) | LuxOFP (Tumor 3) | LuxKate (Tumor 3) | LuxNeon (B16F10) | LuxOFP (B16F10) | LuxKate (B16F10) |
|-----------|-------------------|------------------|-------------------|-------------------|------------------|-------------------|
| HeLa      | ~0                | ~0               | ~0                | ~0                | ~0               | ~0                |
| Tumor 3   | ~0                | ~0               | ~0                | ~0                | ~0               | ~0                |
| B16F10    | ~0                | ~0               | ~0                | ~0                | ~0               | ~0                |
</details>

Figure 4. Multiplexed bioluminescence imaging of tumor xenografts in vivo   
(A) $6 \times 10^{5}$ of various luciferase-expressing HeLa cells were injected into the left (luxNeon)/right (Nanolantern) dorsolateral trapezius regions and the left (luxGold)/right (luxOFP) dorsolateral thoracolumbar regions of NGS mice. Due to the high specificity of neoLux1.2, luminescence signals from luxNeon, luxGold, and luxOFP were exclusively detectable following intravenous injection with DTZ but not with CTZ. Conversely, Nanolantern emitted light in the presence of CTZ, allowing substrate-resolved orthogonal imaging using all ATP-independent luciferases. Signals from luxNeon, luxGold, and luxOFP were effectively resolved after linear unmixing, enabling simultaneous multi-color imaging in the same subject.  
(B) Spectral unmixing of luxNeon/luxKOk/luxOFP (top) and luxNeon/luxOFP/luxKate (bottom) combinations in mice. The composite image merges three distinct signals, showing their spatial distribution in vivo.  
(C) HeLa cells expressing either luxNeon, luxOFP, or luxKate were mixed in various pairwise proportions (pie charts) and engrafted subcutaneously in NGS mice at different sites. Images were spectrally unmixed to derive signals from each channel (from left to right: 520, 570, and $670\mathrm{nm}$ ) and merged as the composite image.  
(D) Mixtures of three-population HeLa cells expressing luxNeon, luxOFP, and luxKate with various mixed percentages (indicated by the pie charts) were prepared to simulate cancer heterogeneity. Spectrally unmixed images were used to distinguish the proportions of each population at different sites in vivo.

(legend continued on next page)

substrate biodistribution among different luciferin substrates inevitably introduce imaging biases.

Our designer bioluminescent probes provide an innovative solution to address the multiplexing challenge. First, our designer probes are specific to one synthetic luciferin, DTZ, preventing substrate cross-reactivity. This unique feature enables the use of two ATP-independent luciferases for imaging within a single animal, thereby mitigating fundamental imaging biases. To demonstrate this, we first produced lentivirus-transduced HeLa cell lines that stably express either Nanolantern $^{48}$ (an RLuc-Venus fusion), luxNeon, luxGold, luxKOk, luxOFP, or luxKate (note: we selected Nanolantern because RLuc does not cross-react with DTZ; by contrast, the brighter Antares2 and ReNL [enhanced Nanolantern], both derived from NLuc, exhibited activity with DTZ; Figure S3C). We verified their luminescence intensity, emission spectra, and expression in cells (Figure S7) and subsequently used these cell lines for subcutaneous xenograft experiments in mice. Due to the high substrate specificity, luxNeon, luxGold, and luxOFP can be selectively illuminated only after the administration of DTZ (Figure 4A, right), whereas Nanolantern is reactive only with coelenterazine (CTZ) (Figure 4A, left). This substrate-specific feature offers users the chemo-selectivity to image a particular labeled event at the desired time point. Second, the photons emitted from our efficient FRET probes can be spectrally resolved by standard band-pass filters (Figure S6B). This capability was further confirmed in xenograft models, where the signals were simultaneously distinguished using IVIS filters (Figure 4A, right), eliminating the need for multiple sequential substrate administrations. This streamlined approach alleviates complexities in the experimental setup, simplifies data analysis, and minimizes time constraints and additional stress on the animals. We also demonstrated that the luminescence signals from two other combinations—luxNeon/luxKOk/luxOFP and luxNeon/luxOFP/luxKate—can also be distinguished in vivo using standard IVIS filters and spectral unmixing (Figure 4B), which highlights the high FRET efficiencies for easy spectral unmixing and versatility of our designer bioluminescent probes.

Cancer heterogeneity is a major factor in the complexity of cancer treatment and research, including how cancers develop, metastasize, and respond to treatments. $^{49}$ However, effective, non-invasive, and real-time methods to image tumor heterogeneity in vivo are lacking. To assess the effectiveness of our FRET probes in monitoring heterogeneous environments in living animals, we established subcutaneous xenografts of two-population (Figure 4C) and three-population (Figure 4D) mixed HeLa cells with different proportions in which each population is labeled with either luxNeon, luxOFP, or luxKate. In this model, we were able to distinguish heterogeneous tumors with varying cell populations in vivo after spectral unmixing. We continuously acquired the unmixed images for 14 days post heterogeneous tumor implantation (Figures 4E and S8A). The results showed that we can monitor the growth of each population over time, indicating that these cell mixtures can be simultaneously spectrally resolved at the same location during a single imaging event. This enables real-time and non-invasive observation of temporal dynamic changes in tumor composition.

We further applied this approach to image the mixtures of heterogeneous HeLa and B16F10 melanoma tumors using these distinct FRET probes. After unmixing, we successfully differentiated the signals to monitor the growth of each labeled cell type in vivo over 14 days. We observed that the tumor with a subpopulation of B16F10 melanoma cells (Figure 4F, right) proliferated more than other subpopulations and suppressed the growth of the luxKate-labeled HeLa subpopulation. This suppression was not seen in tumors composed entirely of HeLa cells (Figure 4F, left). To confirm our in vivo analysis, we harvested tumor 4 at the study endpoint, followed by fluorescence-activated cell sorting (FACS) to quantify the relative contribution of each subpopulation in which the endpoint validation agreed with our observation of tumor subpopulations in vivo (Figures S8B and S8C). We also noticed varying growth patterns among tumors at different sites between individual animals (Figure S9), underscoring the complexity and unpredictable nature of cancer heterogeneity in live animals. $^{50}$ These findings highlight the capacity of our non-invasive luminescent toolkit to offer prolonged dynamic, on-site information without the need to sacrifice the mice and deliver precise spatiotemporal resolution in vivo, allowing for the simultaneous detection of multiple probes using a single luciferin substrate administration. The high specificity and multiplexing ability of our probes represent a leap forward in the in vivo analysis of complex biological systems in real time.

# DISCUSSION

The historical reliance on ATP-dependent FLuc for in vivo imaging, imposing a notable metabolic burden particularly critical in pre-clinical studies spanning extended durations, $^{42,51,52}$ underscores the need for a transition to mechanistically superior ATP-independent luciferases. Our collection of designer luciferases, characterized by ATP-independency, small size, robust folding, extreme stability, and excellent substrate specificity, positions them as preferable probes for bioimaging applications. They are particularly ideal for incorporation into viral gene delivery systems, which often have limited cargo capacity. The simultaneous dual- and triple-luciferase assay setups that we demonstrated here can ensure robust and more reproducible bioassay results for biomedical research and drug discovery.

We strive to accelerate biological discovery by offering open-source recipes and designed sequences, along with cost-effective and widely available buffers and substrates. With our probes, the expenses are markedly lower (\$0.01 for each assay well and \$5 for each mouse injection) compared with current luciferase assay kits and luciferin injections, which can cost \$0.9 per well and \$46 per injection. This substantial cost reduction along with economical instrumentation $^{53}$ can facilitate the widespread implementation of luminescence imaging across many laboratories, making the technology accessible and beneficial to all.

The challenge of deep tissue imaging lies ahead, where the emission of more red-shifted photons can effectively penetrate tissues for improved sensitivity. $^{53}$ To address this challenge, research must focus on investigating new synthetic luciferins with red-shifted emission, enhanced stability, solubility, and biocompatibility. As our understanding of luciferase design principles deepens, the translation of experimental data and enzyme knowledge into training deep-learning models for the creation of new designer luciferases becomes increasingly feasible. The ongoing revolution in de novo protein design algorithms holds great promise to design more accurate and efficient enzyme catalysts. $^{54-56}$ By applying these techniques and concepts to the field of luminescence imaging, designing artificial luciferases with tailored properties could become straightforward, moving us closer to the rational design of luciferases optimized for particular biomedical applications.

# Conclusions

Currently, there is a lack of genetically encoded probes capable of imaging and tracking biological events across molecular, cellular, and individual levels. Our strategy in creating designer luciferases represents a significant advancement in the development of ideal luminescent toolkits, overcoming the limitations imposed by native luciferases. For the first time, a fully artificial enzyme illuminates biological processes across micro to macro scales—from individual proteins and cellular cultures to in vivo heterogeneous tumor models—which provide a versatile and non-invasive platform for real-time, multiplexed studies of biological events, showcasing the power of de novo protein design.

# EXPERIMENTAL PROCEDURES

# Materials and general methods

Synthetic genes and oligonucleotides were purchased from Integrated DNA Technologies (IDT). The synthetic genes (Table S1) were inserted into a modified Golden-Gate-compatible ccdB-pET29b vector, containing a C-terminal hexahistidine tag. Restriction endonucleases, Q5 PCR polymerase, T5 exonuclease, Phusion DNA polymerase, Taq DNA ligase, and T4 ligase were purchased from NEB. Plasmid DNA, PCR products, or digested fragments were purified by Zymo purification kits or Sydlab spin columns. DNA sequences were analyzed by Genewiz. CTZ was purchased from Gold Biotechnology. DTZ was purchased from MedChemExpress. All other coelenterazine analogs (bis-CTZ, bisdeoxycoelenterazine; f-CTZ, f-coelenterazine; e-CTZ, e-coelenterazine; PP-CTZ, methoxy e-coelenterazine; v-CTZ, v-coelenterazine; h-CTZ, 2-deoxycoelenterazine; and PP3-CTZ, methoxy eCTZ-F) were ordered from NanoLight. DTZ stock solutions (5 mM) were prepared in 1:1 = EtOH:isopropanol with 0.01 N HCl and stored in a -80°C freezer. All other chemicals were purchased from Fisher Scientific or VWR and used without further purification. ÄKTA pure M with UNICORN 7 Workstation control (Cytiva), coupled with a Superdex 75 Increase 10/300 GL or Superdex 200 Increase 10/ 300 GL column, was used for SEC. CD spectra and CD melting experiments were performed by default setting on a J-1500 Circular Dichroism Spectropolarimeter (Jasco). DNA and protein concentrations were determined by a Take3 plate with Biotek Synergy H1 plate reader. All luminescence measurements were acquired by a Biotek Synergy H1 plate reader, with or without indicated filters. To convert the relative light unit (RLU) to the number of photons, the H1 plate reader was calibrated as previously described. $^{[57]}$ SDS PAGE and luminescence images were captured by an Amersham ImageQuant 800. HEK293T (CRL11268), HeLa (CCL-2), and B16F10 (CCL-6475) cells were originally obtained from ATCC. HEK293F cell was originally obtained from Thermo Fisher Scientific. Microscopic images were taken using Revvity Opera Phenix Plus (UCSC Chemical Screening Center). In vivo images were taken using IVIS Lumina III. Images were analyzed using the Fiji image analysis software. No unexpected or unusually high safety hazards were encountered.

# General procedures for protein production and purification

Transformed BL21 (DE3) cells carrying the gene of interest were grown at $37^{\circ}$ C for 18 h in LB medium supplemented with kanamycin. Cells were diluted at a 1:25 ratio in 50 mL of fresh TB medium (with kanamycin), grown at $37^{\circ}$ C for 4 h, and then induced by 0.5 mM IPTG for 1 h at $37^{\circ}$ C, followed by an additional 18 h shaking at $25^{\circ}$ C. Cell pellets were collected by centrifugation at 4,000 g for 10 min and resuspended in 20 mL of lysis buffer (20 mM Tris-HCl pH 8.0, 300 mM NaCl, 30 mM imidazole, and Pierce protease inhibitor tablets). Cell resuspensions were lysed by sonication for 3 min (sonicate for 10 s and pause for 10 s per cycle; 9 cycles). Lysates were clarified by centrifugation at 15,000 g at $12^{\circ}$ C for 45 min and pre-equilibrated with 600 $\mu$ L of Ni-NTA agarose beads at $4^{\circ}$ C for 30 min. The resin was washed twice with 10 mL of wash buffer (20 mM Tris-HCl pH 8.0, 300 mM NaCl, and 30 mM imidazole), followed by elution with 1.2 mL of elution buffer (20 mM Tris-HCl pH 8.0, 300 mM NaCl, and 300 mM imidazole). The eluted proteins were purified by SEC in 20 mM Tris-HCl and 300 mM NaCl pH 8.0 buffer. Fractions were collected based on A280 trace, snap-frozen in liquid nitrogen, and stored at $-80^{\circ}$ C.

# General in vitro photophysical properties characterization of luciferases and FRET pairs

All luminescence enzymatic reactions were carried out in white 96-well microplates (Corning 3912). For characterization of luciferase photophysical properties, enzyme reactions were carried out immediately after adding corresponding luciferin substrate into the purified protein solutions, followed by measurement of luminescence signals using Synergy H1 plate reader every 1 min for a total of 15 min (0.1 s integration time for every read; endpoint/kinetic read mode; luminescence fiber as the optic type; gain set at 120). To determine luciferase kinetic parameters, 50 $\mu$ L of 2-fold serial diluted DTZ was added into 50 $\mu$ L of 2 nM purified protein samples in HBS buffer to initiate the reaction. The RLU values were recorded every minute for at least 30 min using the Synergy H1 plate reader. The highest observable data points were used as approximations for the initial rates, and RLU values were converted into photon·s $^{-1}$ unit using the calibration curve. $^{57}$ The initial rates were normalized to per-enzyme basis to derive the velocity unit (photon·s $^{-1}$ ·molecule $^{-1}$ ) independent of enzyme concentration. To calculate the kinetic parameters (K $_{m}$ and V $_{max}$ ), the triplicate initial rates were used to fit the Michaelis-Menten equation. To measure the signal decay of luciferases and FRET pairs, enzyme reactions were initiated by adding 50 $\mu$ L of 100 $\mu$ M corresponding luciferin substrate into 50 $\mu$ L of 2 nM protein samples in HBS buffer. Signals were recorded every minute for a total of 3 h. To calculate decay half-life (T $_{1/2}$ ), RLU values were used to fit the one-phase decay equation. To measure the substrate specificity of neoLux and native luciferases, 50 $\mu$ L of 50 $\mu$ M DTZ, bis-CTZ, CTZ, h-CTZ, f-CTZ, e-CTZ, v-CTZ, PP-CTZ, and PP3-CTZ were added into 2 nM neoLux1, neoLux1.2, NLuc, RLuc, and GLuc in HBS buffer. Signals were normalized against the highest data point. FRET efficiencies of FRET pairs were calculated based on the recorded luminescence spectra from 300 to 750 nm, with a 4-nm interval under spectral scanning mode after adding corresponding luciferin substrates.

# Construction and screening of neoLux1 combo library

To construct neoLux1 combo library containing the following amino acid substitutions—17-LT, 18-DE, 37-ILV, 83-VLI, 98-VL, and 100-LMI residues—DNA sequence (Table S2) containing degenerative codons was synthesized by IDT and assembled by overlapping PCR. The assembled DNA fragment was inserted into a customized pBAD-ccdb-mScarlet3 plasmid (in frame with a mScarlet3 gene) by Golden Gate cloning, which was then transformed into electrocompetent DH10B cells. After recovering in SOC at $37^{\circ}$ C for 1 h, the cells were plated on $150 \times 15$ mm LB agar plates supplemented with 100 $\mu$ g/mL carbenicillin and 0.02% L-arabinose at a density of $\sim$ 2,000 colonies per plate. Ten plates were incubated at $37^{\circ}$ C overnight and left at $4^{\circ}$ C for another 24 h. For colony-based screening, the plates were sprayed with DTZ solution followed by luminescence imaging using ImageQuant 800 to identify active colonies. 96 colonies were picked and grown in 1 mL of LB supplemented with 100 $\mu$ g/mL carbenicillin and 0.2% L-arabinose in 96-well deep-well culture plates. The plates were shaken at $37^{\circ}$ C for 18 h on a 96-well plate shaker at 1,000 rpm. Cells were harvested by centrifugation at 3,800 g for 15 min. The medium was discarded, and cell pellets were resuspended in 0.25 mL of BugBuster HT protein extraction buffer followed by incubation at room temperature for 30 min. Cellular debris was separated by centrifugation at 3,800 g for 15 min, 200 $\mu$ L of soluble lysates were transferred to a Ni-NTA spin plate and incubated with 100 $\mu$ L of Ni-NTA beads for 30 min to allow binding. Beads were washed twice with 300 $\mu$ L of wash buffer and then protein samples were eluted with 100 $\mu$ L of elution buffer by centrifugation. The fluorescence signal of mScarlet3 was first recorded for normalization of protein expression. To determine luciferase activity, 10 $\mu$ L of eluted protein samples were transferred into a 96-well white plate and mixed with 40 $\mu$ L of HBS buffer. To initiate the reaction, 50 $\mu$ M DTZ in HBS buffer was added to each well, followed by immediate measurement of luminescence signals every 1 min for 15 min. Eight proteins with the highest normalized luminescence signals (Figure S2E) were picked, sequenced, cloned into a pET29b plasmid, and transformed into BL21 strain for further expression and purification.

# Construction and screening of FRET libraries

Based on the AlphaFold2 prediction structures, we first constructed d9, d11, and d13 neoLux1.2-CyOFP1 FRET libraries to validate our prediction, followed by constructing a d13 library for mNeonGreen, a d9 library for mGold, a d6 library for mKOk, and a d6 library for mKate2. The FP sequences were amplified with a 5' end primer (containing the 3' end sequence of neoLux1.2 and 2 NNK degenerate codons) and a 3' end primer (containing the 5' end sequence of the pBAD plasmid). neoLux1.2 and FP fragments were assembled and amplified by overlapping PCR, followed by Gibson assembly into a pre-amplified pBAD backbone. The assembled products were then electronically transformed into DH10B cells and plated onto $150 \times 15$ mm LB plates supplemented with 100 $\mu$ g/mL carbenicillin and 0.02% L-arabinose at a density of $\sim$ 2,000 colonies per plate. For each library, two plates were screened. Plates were incubated at $37^{\circ}$ C with an additional 24 h at $4^{\circ}$ C to allow chromophore maturation. 24 colonies with strong fluorescence signals from each library were picked and grown in 1 mL LB supplemented with 100 $\mu$ g/mL carbenicillin and 0.2% L-arabinose in deep 96-well plates. Selected neoLux-FP FRET pairs were sequenced, expressed, and purified.

# Luciferase thermostability measurement

Purified luciferase samples were diluted to 100 nM in the HBS buffer and subjected to heating at incremental temperatures ranging from 30°C to 100°C using a thermocycler for a duration of 1 h. After heating, protein samples were cooled back to room temperature for 2 h. For luminescence assays, 1 μL of each protein sample was mixed with 49 μL of HBS buffer, and 50 μL of DTZ was added (final enzyme concentration = 1 nM; substrate concentration = 25 μM). Luminescence signals were recorded every 1 min for 1 h. The averages of the three highest data points for each temperature were used to represent the activity, and values were normalized against the average values at 30°C (Figure 1F). T $_{m}$ was determined as the temperature at which 50% of the activity remains using the Boltzmann sigmoidal fit function.

# CD

Purified protein samples were prepared at 15 $\mu$ M in pH 7.4 10 mM phosphate buffer. Spectra from 190 to 260 nm were recorded at 25°C, 50°C, 75°C, 95°C, and, after cooling, back to 25°C. Thermal denaturation was monitored at 220 nm from 25°C to 95°C (1°C-per-min increments).

# Mass spectrometry sample preparation

Purified neoLux1.2 and NLuc were prepared at 1 $\mu$ M in 200 $\mu$ L of pH 7.4 10 mM phosphate buffer and were treated with or without 50 $\mu$ M DTZ for 2 h at room temperature. Protein samples were then concentrated to 1 mg/mL using an Amicon Ultra Centrifugal Filter (3 kDa MWCO) for mass spectrometry analysis. To identify the molecular mass of each protein, intact mass spectra were obtained via reverse-phase LC/MS on an Agilent 6230B TOF on an AdvanceBio RPDesalting column and subsequently deconvoluted by Bioconfirm software (10.0) using a total entropy algorithm.

# General mammalian cell culture, transfection, and luciferase bioassay

HEK293T, HEK293F, and HeLa cell lines were maintained at $37^{\circ}$ C with humidified 5% CO $_{2}$ atmosphere and cultured in Dulbecco's modified Eagle's medium (DMEM, Gibco), FreeStyle 293 expression medium (Freestyle, Gibco), and Eagle's minimum essential medium (MEM, Gibco), supplemented with 10% fetal bovine serum (FBS, Cytiva), respectively. For transient transfection, cells were reverse transfected with a mixture of FuGENE HD transfection reagent and plasmid DNA (at a ratio of 1:3), followed by seeding into a cell-culture-treated 96-well white plate. At 18–24 h post transfection, cells were washed with DPBS and lysed by adding 15 $\mu$ L of CelLytic M solution per well, followed by incubation at $37^{\circ}$ C on a 96-well plate shaker for 15 min. Cell lysates were mixed with 35 $\mu$ L of HBS buffer and 50 $\mu$ L of 50 $\mu$ M DTZ. Luminescence signals were obtained every 1 min (0.1 s integration and 10 s shaking between each interval) for a total of 30 min. Biological and technical triplicates were obtained to calculate the mean and SEM.

# Ratiometric dual-luciferase assay with internal standard

Different cell lines at various cell numbers were transfected with varying amounts of plasmid mixtures and transfection reagents in which the protein expression can vary under each of these conditions. For transfection of different plasmid amounts, HEK293T cells were reverse co-transfected with 100, 50, and 10 ng of CMV-luxNeon and 10, 5, and 1 ng of CMV-luxOFP (10:1 ratio) at a cell density of 30,000 cells per well. For different cell types, HEK293T, HeLa CCL2, and melanoma B16F10 cells were reverse co-transfected with 100 ng of CMV-luxNeon and 10 ng of CMV-luxOFP at a cell density of 12,500 cells per well. For different cell numbers, HEK293T cells at a cell density of 25,000, 12,500, and 6,250 cells per well were reverse co-transfected with 100 ng of CMV-luxNeon and 10 ng of CMV-luxOFP. At 24 h post transfection, cells were washed by DPBS and lysed by CelLytic M for luciferase assay. Luminescence signals were obtained every 1 min for 15 min under 508/20- and 620/40-nm filters (filter switching mode). The 508/620 ratios were calculated using the raw data obtained from each respective channel.

# Luciferase reporter assay with response elements

HEK293T cells were reverse transfected with either 100 ng of CRE-luxNeon (cAMP/PKA signaling pathway), NF- $\kappa$ B-luxNeon (NF- $\kappa$ B signaling pathway), TCF-LEF-luxNeon (Wnt signaling pathway), AP1-luxNeon (JNK signaling pathway), or TGF- $\beta$ -luxNeon plasmid (Table S3). The cells were seeded at a cell density of 30,000 cells per well. At 18 h post transfection, the medium was replaced with 90 $\mu$ L of FBS-free medium, followed by adding 10 $\mu$ L of 10x concentration of inducers, including FSK, human tumor necrosis factor alpha (TNF- $\alpha$ ), lithium chloride, phorbol 12-myristate 13-acetate (PMA), or transforming growth factor $\beta$ (TGF- $\beta$ ), to the cells transfected with plasmid containing their corresponding response elements. After 6–18 h of stimulation, cells were washed and lysed for luciferase assay. The highest three data points were averaged and normalized to the corresponding non-stimulated control to calculate the fold of change.

# Triple-luciferase assay with internal standard

HEK293T cells were reverse co-transfected with NF- $\kappa$ B-luxNeon, CRE-luxGold, and CMV-luxOFP plasmids. The cells were grown in a tissue-culture-treated white 96-well plate at 30,000 cells per well cell density. 18 h after transfection, the medium was replaced with 10 $\mu$ M FSK and 100 ng/mL TNF- $\alpha$ , 10 $\mu$ M FSK, 100 ng/mL TNF- $\alpha$ , or no inducer, respectively, in complete medium for stimulation. 6 h after stimulation, cells were washed with DPBS and lysed by adding 15 $\mu$ L of CellLytic M, followed by incubation for 15 min.

Luciferase assay was performed by mixing the lysates with 35 $\mu$ L of HBS plus 50 $\mu$ L of DTZ (50 $\mu$ M). The luminescent signal was recorded under 508/20- and 620/40-nm filters, followed by another measurement under 540/25- and 620/40-nm filters. To eliminate a time-dependent signal decay artifact, the signal from the 508/20-nm channel and the signal from the 540/25-nm channel were both normalized with the corresponding signal from the 620/40-nm channel to give 508/620 and 540/620 ratios.

# Spectral unmixing for bioassay

To obtain the matrix for spectral unmixing in triple-luciferase assay, NF- $\kappa$ B-luxNeon or CRE-luxGold plasmid was solo-transfected and induced by either TNF- $\alpha$ or FSK in HEK239T cells. This is based on the following two equations: (1) signal $_{508}$ = luxNeon $_{508}$ + a × luxGold $_{540}$ and (2) signal $_{540}$ = luxGold $_{540}$ + b × luxNeon $_{508}$ . Factor a can be calculated by signal $_{508}$ /luxGold $_{540}$ when luxNeon $_{508}$ equals zero. Therefore, factor a is calculated by dividing the signal from solo CRE-luxGold-transfected and FSK-induced cells at 508-nm (signal $_{508}$ ) and 540-nm channels (luxGold $_{540}$ ). Similarly, factor b can be calculated by dividing the signal from solo NF- $\kappa$ B-luxNeon-transfected and TNF- $\alpha$ -induced cells at 540-nm (signal $_{540}$ ) and 508-nm channels (luxNeon $_{508}$ ). Based on equations (1) and (2), we can infer that luxGold $_{540}$ = (signal $_{540}$ - b × signal $_{508}$ )/(1 - a × b) and luxNeon $_{508}$ = (signal $_{508}$ - a × signal $_{540}$ )/(1 - a × b). Unmixing 508/620 and 540/620 ratios is similar to the abovementioned in which NF- $\kappa$ B-luxNeon/CMV-luxOFP or CRE-luxGold/CMV-luxOFP plasmid mixtures (10:1 ratio) were co-transfected and induced by either TNF- $\alpha$ or FSK in HEK239T cells to derived factor a and b for ratios linear unmixing.

# Real-time live-cell assay

HEK293F cells were reverse co-transfected with 50 ng of CRE-luxNeon-PEST and CMV-luxOFP (10:1 ratio) and were grown in 6-well plates at a density of 500,000 cells per mL. At 24 h post transfection, cells were treated with 100 $\mu$ M FSK to induce the expression of luxNeon-PEST. Cell suspensions were taken to measure the luminescence signals under both 508/20- and 620/40-nm channels (filter switch per well) every 30 min. After 4 h of FSK induction, 25 $\mu$ M KG-501 was added to inhibit the CREB-dependent transcription, followed by an additional 4 h of continuous luminescence measurement. To normalize cell numbers, 508/620 ratios were calculated. Untreated negative controls were also used to normalize each data point.

# Generation of lentivirus-transduced stable cell lines

pFUGW-Nanolantern, pFUGW-luxNeon, pFUGW-luxGold, pFUGW-luxKOk, pFUGW-luxOFP, and pFUGW-luxKate were constructed and sequenced by whole-plasmid sequencing. The medium of HEK293T cells was replaced 4 h before transfection. Plasmid mixtures were prepared in Opti-MEM under the proportion of pVSV-G:psPAX2:pFUGW plasmid encoding the corresponding luciferase = 0.1:0.1:0.2 μg. 2.4 μL of FuGENE HD was added to the DNA-Opti-MEM mixture, followed by vigorous vortexing, and left at room temperature for 15 min. HEK293T cells were trypsinized and prepared to a concentration of 3.6 × 10 $^{6}$ cells/mL and added to the FuGENE-DNA mixture. The cells were then plated into wells of a 24-well plate. DMEM medium was replaced 16 h after transfection. Viral supernatant was harvested 48 h post transfection and filtered with a 0.45-μm-pore-size syringe filter. 400 μL of undiluted supernatant with polybrene (8 μg/mL) was added to 2.5 × 10 $^{5}$ cells in 24-well plates for infection. The medium was replaced 48 h post infection. FRET probe expression and infection efficiency were confirmed and estimated by fluorescence microscopy using Opera Phenix Plus. The following excitation/emission filters were used: 488/500–530 nm for luxNeon, 488/515–550 nm for luxGold, 488/571–596 nm for luxKOk, 488/605–630 nm for luxOFP, and 561/650–680 nm for luxKate. Cells transduced with high copy numbers were sorted through flow cytometry at the UCSC Flow Cytometry Facility. The top 10% of fluorescent cells were collected and maintained with regular cell culture practice afterward.

# Microscopy and linear unmixing

Cells were seeded in a 96-well PhenoPlate at a density of $1.5 \times 10^{4}$ per well. After 24 h, cells were transiently transfected with CMV-luxNeon, CMV-luxGold, CMV-luxKOk, CMV-luxOFP, CMV-luxKate, DAKAP-luxNeon, H2B-luxOFP, and LynluxGold. Before imaging, the medium of cells was replaced by Hanks' balanced salt solution (HBSS), and DTZ was added to each well to a final concentration of 25 $\mu$ M. Images were taken on an Opera Phenix Plus. The internal environmental chamber was set to 37°C, with a 20× water immersion objective NA 1.0, two-peak autofocus corrections, and 10-s exposure time, and the following emission channels were used: 500–530, 515–550, 571–596, 605–630, and 650–680 nm. Images were exported and analyzed using ImageJ. Mixing matrix and linear unmixing were performed using the SpectralUnmixing Plugin.

# Xenograft mouse model and multiplexed in vivo imaging

NSG male mice were housed in individually ventilated cages under a 12-h light/dark cycle, with ad libitum access to standard food and water. All animal procedures were approved by the UC Santa Cruz Institutional Animal Care and Use Committee. Individual HeLa CCL2 stable cell lines expressing either Nanolantern, luxNeon, luxGold, luxKOk, luxOFP, or luxKate, and B16F10 cell line expressing luxNeon, were trypsin-dissociated, counted using a hemocytometer, and prepared to final cell numbers of $6 \times 10^{5}$ per injection site in FBS-free DMEM containing 50% Matrigel matrix (Corning). 8- to 12-week-old male NSG mice were first anesthetized using isoflurane. Cells were subcutaneously injected into the locations, as shown in Figure 4. Mice were kept under a heat lamp for 2–3 min for the cells to settle. Before each imaging session, mice were anesthetized by isoflurane.

In the substrate-unmixing experiments, mice were imaged 4 days post tumor implantation using an IVIS Lumina III imager (Perkin Elmer) after intravenous (i.v.) administration of 0.6 $\mu$ mol DTZ. The following conditions were used for image acquisition after DTZ administration: exposure time = 60 s, binning = medium, field of view = 21.6 × 21.6 cm, f/stop = 1.2, and emission filters 520 ± 20, 570 ± 20, and 620 ± 20 nm (for the luxNeon/luxGold/luxOFP combination). After 4 h, the second imaging session was performed after i.v. administration of 0.6 $\mu$ mol CTZ. Image acquisition after CTZ administration was performed under the following conditions: exposure time = 20 s, binning = medium, field of view = 21.6 × 21.6 cm, f/stop = 1.2, and emission filter 520 nm. Both DTZ and CTZ were dissolved in a 100- $\mu$ L solution containing 8% glycerol, 10% ethanol, 10% hydroxypropyl- $\beta$ -cyclodextrin, and 35% PEG 400 in water. All solutions were filtered with 0.22- $\mu$ m pore filters prior to administration.

In the spectral unmixing experiments, 1, 4, 7, 10, and 14 days post tumor implantation, images from different channels were obtained using the following conditions after i.v. administration of 0.6 $\mu$ mol DTZ: exposure time = 60 s, binning = medium, field of view = 12.5 × 12.5 cm, f/stop = 1.2, and emission filters 520 ± 20, 570 ± 20, and 670 ± 20 nm (for both luxNeon/luxKOk/luxOFP and luxNeon/luxOFP/luxKate combinations). Five images were continuously acquired for each imaging session, and three images with highest signal were used for downstream analysis. Images were then exported and analyzed using ImageJ SpectralUnmixing plugin and Living Image 4.5.4 software.

# Endpoint analysis by flow cytometry

At the endpoint (day 16), animals were euthanized with CO $_{2}$ . Tumors were removed and minced into tiny pieces, treated with a digestion solution (20 U/mL DNase I and 2 mg/mL collagenase D in DMEM + 10% FBS), and left in a 37°C incubator with gentle shaking for 15 min. Digestion was then quenched using an equal volume of cold DMEM + 10% FBS and put immediately on ice. The cells were pelleted, resuspended in DPBS containing 1 mM EDTA and 1% FBS, and further dissociated by pressing through a 70-μm strainer. Flow cytometry was performed using BD Cytoflex LX. The following filters were used: B525-FITC (488 nm Ex/525 nm Em), B610-ECD (488 nm Ex/610 nm Em), and Y675-PC5 (561 nm Ex/675 nm Em). For positive control (Figure S8B), the compensation matrix was set using untreated HeLa cells and cultured cells expressing a single either luxNeon, luxOFP, or luxKate probe. For tumor cell identification (Figure S8C), the compensation matrix was created using untreated HeLa cells and dissociated tumor cells expressing a single probe. Data were analyzed using FlowJo v10.

# Statistical analysis and reproducibility

No statistical methods were used to pre-determine the sample size. Results were reproduced using different batches of pure proteins on different days. Microscopic fluorescence and luminescence images were repeated in biological triplicate with similar results. Unless otherwise indicated, data are shown as mean $\pm$ SEM of technical triplicate. Data were analyzed and plotted using GraphPad Prism 10, seaborn, and matplotlib.

# RESOURCE AVAILABILITY

# Lead contact

Requests for further information and resources should be directed to and will be fulfilled by the lead contact, Andy Hsien-Wei Yeh (hsyeh@ucsc.edu).

# Materials availability

The plasmids for neoLux1.2, luxNeon, luxGold, luxKOk, luxOFP, and luxKate expression in E. coli and mammalian cells are available on Addgene, a nonprofit plasmid repository.

# Data and code availability

The Rosetta macromolecular modeling suite (https://www.rosettacommons.org) is freely available for academic and not-for-profit research. All original code is available in this paper's supplemental information. The designed neo-Lux1.2 sequence was deposited to GenBank under the accession number PQ318324. The design model of neoLux1.2 and source data for all main figures are provided in this paper. Other data reported in this paper will be shared by the lead contact upon reasonable request.

# ACKNOWLEDGMENTS

We thank Eefei Chen at the Macromolecular Structure Function Core Facility, UCSC, for assistance with CD measurements. We thank Dr. Ming-Ru Wu at Dana-Farber Cancer Institute for providing pFUGW, pVSV-G, and psPAX2 plasmids and the B16F10 cell line. We thank Dr. Shaheen Sikandar at UCSC for providing NSG male mice. We thank Bari Nazario at IBSC Flow Cytometry Facility, UCSC, for assisting with FACS sorting and analysis. We thank Ian Humphreys for the initial discussion on the prediction of FRET pairs using AlphaFold2, Xingting Li for help with mass spectrometry analysis of proteins, and Gyu Rie Lee and David Baker for valuable discussions at the Institute for Protein Design, UW. The graphical abstract and Figures 2E, 3A, 4A, and 4C were partially made with BioRender.com. Research reported in this publication was partially supported by start-up funding from UCSC, the National Institute of Biomedical Imaging and Bioengineering of the National Institutes of Health under award number R00EB031913, A23-0825 industry fund, and 2024-337820 from the Chan Zuckerberg Initiative DAF, an advised fund of the Silicon Valley Community Foundation. The content is solely the responsibility of the authors and does not necessarily represent the official views of the National Institutes of Health. We extend our heartfelt congratulations to David Baker for his pioneering contributions to computational protein design, which is recognized by the 2024 Nobel Prize in Chemistry.

# AUTHOR CONTRIBUTIONS

A.H.-W.Y. conceived the project, conceptualized the computational luciferase design strategies, and supervised this work. J.Y.-H.C. performed library construction and screening, in vitro protein characterization, and cell-based bioassays. Q.S. generated stable cell lines and performed microscopic and in vivo imaging. X.P. carried out the computational prediction and analysis of FRET pairs. J.d.D.H., J.W., and W.S. helped with cloning and library screening. J.Y.-H.C., Q.S., and A.H.-W.Y. processed and analyzed the data. A.H.-W.Y. wrote the initial manuscript. All authors discussed the results and contributed to the final manuscript.

# DECLARATION OF INTERESTS

A.H.-W.Y., J.Y.-H.C., Q.S., and J.d.D.H. are co-inventors in a provisional patent application covering the contents described in this article. A.H.-W.Y. is a shareholder and a scientific advisor of Monod Bio.

# SUPPLEMENTAL INFORMATION

Supplemental information can be found online at https://doi.org/10.1016/j.chempr.2024.10.013.

Received: August 8, 2024

Revised: September 18, 2024

Accepted: October 11, 2024

Published: November 12, 2024

# REFERENCES

1. Wang, M., Da, Y., and Tian, Y. (2023). Fluorescent proteins and genetically encoded biosensors. Chem. Soc. Rev. 52, 1189–1214. https://doi.org/10.1039/d2cs00419d.   
2. Frei, M.S., Mehta, S., and Zhang, J. (2024). Next-generation genetically encoded fluorescent biosensors illuminate cell signaling and metabolism. Annu. Rev. Biophys. 53, 275–297. https://doi.org/10.1146/annurev-biophys-030722-021359.   
3. Townsend, K.M., and Prescher, J.A. (2024). Recent advances in bioluminescent probes for neurobiology. Neurophotonics 11, 024204. https://doi.org/10.1117/1.NPh.11.2.024204.   
4. Yeh, H.W., and Ai, H.W. (2019). Development and applications of bioluminescent and chemiluminescent reporters and biosensors. Annu. Rev. Anal. Chem. (Palo Alto. Calif) 12, 129–150. https://doi.org/10.1146/annurev-anchem-061318-115027.   
5. Liu, S., Su, Y., Lin, M.Z., and Ronald, J.A. (2021). Brightening up biology: advances in luciferase systems for in vivo imaging. ACS Chem. Biol. 16, 2707–2718. https://doi.org/10.1021/acschembio.1c00549.   
6. Wu, N., Kobayashi, N., Tsuda, K., Unzai, S., Saotome, T., Kuroda, Y., and Yamazaki, T. (2020). Solution structure of Gaussia luciferase with five disulfide bonds and identification of a putative coelenterazine binding cavity by heteronuclear NMR. Sci. Rep. 10, 20069. https://doi.org/10.1038/s41598-020-76486-4.   
7. Loening, A.M., Wu, A.M., and Gambhir, S.S. (2007). Red-shifted Renilla reniformis luciferase variants for imaging in living subjects. Nat. Methods 4, 641–643. https://doi.org/10.1038/Nmeth1070.   
8. Hall, M.P., Unch, J., Binkowski, B.F., Valley, M.P., Butler, B.L., Wood, M.G., Otto, P., Zimmerman, K., Vidugiris, G., Machleidt, T., et al. (2012). Engineered luciferase reporter from a deep sea shrimp utilizing a novel imidazopyrazinone substrate. ACS Chem. Biol. 7, 1848–1857. https://doi.org/10.1021/cb3002478.   
9. Yeh, H.-W., Xiong, Y., Wu, T., Chen, M., Ji, A., Li, X., and Ai, H.-W. (2019). ATP-independent bioluminescent reporter variants to improve in vivo imaging. ACS Chem. Biol. 14, 959–965. https://doi.org/10.1021/acschembio.9b00150.   
10. Syed, A.J., and Anderson, J.C. (2021). Applications of bioluminescence in biotechnology and beyond. Chem. Soc. Rev. 50, 5668–5705. https://doi.org/10.1039/d0cs01492c.   
11. Xiong, Y., Zhang, Y., Li, Z., Reza, M.S., Li, X., Tian, X., and Ai, H.-W. (2022). Engineered Amber-emitting nano luciferase and its use for immunobioluminescence imaging in vivo. J. Am. Chem. Soc. 144, 14101–14111. https://doi.org/10.1021/jacs.2c02320.   
12. Iwano, S., Sugiyama, M., Hama, H., Watakabe, A., Hasegawa, N., Kuchimaru, T., Tanaka, K.Z., Takahashi, M., Ishida, Y., Hata, J., et al. (2018). Single-cell bioluminescence imaging of deep tissue in freely moving animals. Science 359, 935–939. https://doi.org/10.1126/science.aaq1067.   
13. Delroisse, J., Duchatelet, L., Flammang, P., and Mallefet, J. (2021). Leaving the dark side? Insights into the evolution of luciferases. Front. Mar. Sci. 8, 673620. https://doi.org/10.3389/fmars.2021.673620.   
14. Yeh, A.H.-W., Norn, C., Kipnis, Y., Tischer, D., Pellock, S.J., Evans, D., Ma, P., Lee, G.R., Zhang, J.Z., Anishchenko, I., et al. (2023). De novo design of luciferases using deep learning. Nature 614, 774–780. https://doi.org/10.1038/s41586-023-05696-3.

15. Yeh, H.W., Karmach, O., Ji, A., Carter, D., Martins-Green, M.M., and Ai, H.W. (2017). Red-shifted luciferase-luciferin pairs for enhanced bioluminescence imaging. Nat. Methods 14, 971–974. https://doi.org/10.1038/Nmeth.4400.   
16. Dauparas, J., Anishchenko, I., Bennett, N., Bai, H., Ragotte, R.J., Milles, L.F., Wicky, B.I.M., Courbet, A., de Haas, R.J., Bethel, N., et al. (2022). Robust deep learning-based protein sequence design using ProteinMPNN. Science 378, 49–56. https://doi.org/10.1126/science.add2187.   
17. Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M., Ronneberger, O., Tunyasuvunakool, K., Bates, R., Žídek, A., Potapenko, A., et al. (2021). Highly accurate protein structure prediction with AlphaFold. Nature 596, 583–589. https://doi.org/10.1038/s41586-021-03819-2.   
18. Corbella, M., Pinto, G.P., and Kamerlin, S.C.L. (2023). Loop dynamics and the evolution of enzyme activity. Nat. Rev. Chem. 7, 536–547. https://doi.org/10.1038/s41570-023-00495-w.   
19. Frappier, V., and Najmanovich, R.J. (2014). A coarse-grained elastic network atom contact model and its use in the simulation of protein dynamics and the prediction of the effect of mutations. PLoS Comput. Biol. 10, e1003569. https://doi.org/10.1371/journal.pcbi.1003569.   
20. Wang, J., Lisanza, S., Juergens, D., Tischer, D., Watson, J.L., Castro, K.M., Ragotte, R., Saragovi, A., Milles, L.F., Baek, M., et al. (2022). Scaffolding protein functional sites using deep learning. Science 377, 387–394. https://doi.org/10.1126/science.abn2100.   
21. Sumida, K.H., Núñez-Franco, R., Kalvet, I., Pellock, S.J., Wicky, B.I.M., Milles, L.F., Dauparas, J., Wang, J., Kipnis, Y., Jameson, N., et al. (2024). Improving protein expression, stability, and function with ProteinMPNN. J. Am. Chem. Soc. 146, 2054–2061. https://doi.org/10.1021/jacs.3c10941.   
22. Kortemme, T. (2024). De novo protein design—from new structures to programmable functions. Cell 187, 526–544. https://doi.org/10.1016/j.cell.2023.12.028.   
23. Cao, L., Goreshnik, I., Coventry, B., Case, J.B., Miller, L., Kozodoy, L., Chen, R.E., Carter, L., Walls, A.C., Park, Y.-J., et al. (2020). De novo design of picomolar SARS-CoV-2 miniprotein inhibitors. Science 370, 426–431. https://doi.org/10.1126/science.abd9909.   
24. Sarrion-Perdigones, A., Chang, L., Gonzalez, Y., Gallego-Flores, T., Young, D.W., and Venken, K.J.T. (2019). Examining multiple cellular pathways at once using multiplex hextuple luciferase assaying. Nat. Commun. 10, 5710. https://doi.org/10.1038/s41467-019-13651-y.   
25. Dijkema, F.M., Nordentoft, M.K., Didriksen, A.K., Corneliussen, A.S., Willemoës, M., and Winther, J.R. (2021). Flash properties of Gaussia luciferase are the result of covalent inhibition after a limited number of cycles. Protein Sci. 30, 638–649. https://doi.org/10.1002/pro.4023.   
26. Jiang, T., Du, L., and Li, M. (2016). Lighting up bioluminescence with coelenterazine: strategies and applications. Photochem. Photobiol. Sci. 15, 466–480. https://doi.org/10.1039/c5pp00456j.   
27. Markova, S.V., Larionova, M.D., and Vysotski, E.S. (2019). Shining light on the secreted luciferases of marine copepods: current knowledge and applications. Photochem. Photobiol. 95, 705–721. https://doi.org/10.1111/php.13077.   
28. Lambert, T.J. (2019). FPbase: a community-editable fluorescent protein database. Nat. Methods 16, 277–278. https://doi.org/10.1038/s41592-019-0352-8.   
29. Shaner, N.C., Lambert, G.G., Chammas, A., Ni, Y., Cranfill, P.J., Baird, M.A., Sell, B.R., Allen, J.R., Day, R.N., Israelsson, M., et al. (2013). A bright monomeric green fluorescent protein derived from Branchiostoma lanceolatum. Nat. Methods 10, 407–409. https://doi.org/10.1038/nmeth.2413.   
30. Lee, J., Liu, Z., Suzuki, P.H., Ahrens, J.F., Lai, S., Lu, X., Guan, S., and St-Pierre, F. (2020). Versatile phenotype-activated cell sorting. Sci. Adv. 6, eabb7438. https://doi.org/10.1126/sciadv.abb7438.

31. Tsutsui, H., Karasawa, S., Okamura, Y., and Miyawaki, A. (2008). Improving membrane voltage measurements using FRET with new fluorescent proteins. Nat. Methods 5, 683–685. https://doi.org/10.1038/nmeth.1235.   
32. Chu, J., Oh, Y., Sens, A., Ataie, N., Dana, H., Macklin, J.J., Laviv, T., Welf, E.S., Dean, K.M., Zhang, F., et al. (2016). A bright cyan-excitable orange fluorescent protein facilitates dual-emission microscopy and enhances bioluminescence imaging in vivo. Nat. Biotechnol. 34, 760–767. https://doi.org/10.1038/nbt.3550.   
33. Shcherbo, D., Murphy, C.S., Ermakova, G.V., Solovieva, E.A., Chepurnykh, T.V., Shcheglov, A.S., Verkhusha, V.V., Pletnev, V.Z., Hazelwood, K.L., Roche, P.M., et al. (2009). Far-red fluorescent tags for protein imaging in living tissues. Biochem. J. 418, 567–574. https://doi.org/10.1042/BJ20081949.   
34. Schaub, F.X., Reza, M.S., Flaveny, C.A., Li, W., Musicant, A.M., Hoxha, S., Guo, M., Cleveland, J.L., and Amelio, A.L. (2015). Fluorophore-NanoLuc BRET reporters enable sensitive in vivo optical imaging and flow cytometry for monitoring tumorigenesis. Cancer Res. 75, 5023–5033. https://doi.org/10.1158/0008-5472.CAN-14-3538.   
35. Suzuki, K., Kimura, T., Shinoda, H., Bai, G., Daniels, M.J., Arai, Y., Nakano, M., and Nagai, T. (2016). Five colour variants of bright luminescent protein for real-time multicolour bioimaging. Nat. Commun. 7, 13718. https://doi.org/10.1038/ncomms13718.   
36. Weihs, F., and Dacres, H. (2019). Red-shifted bioluminescence resonance energy transfer: improved tools and materials for analytical in vivo approaches. Trends Anal. Chem. 116, 61–73. https://doi.org/10.1016/j.trac.2019.04.011.   
37. Brennan, C.K., Yao, Z., Ionkina, A.A., Rathbun, C.M., Sathishkumar, B., and Prescher, J.A. (2022). Multiplexed bioluminescence imaging with a substrate unmixing platform. Cell Chem. Biol. 29, 1649–1660.e4. https://doi.org/10.1016/j.chembiol.2022.10.004.   
38. , G. Thouand and R. Marks, eds. 2 (Springer).   
39. Calabretta, M.M., and Michelini, E. (2023). Current advances in the use of bioluminescence assays for drug discovery: an update of the last ten years. Expert Opin. Drug Discov. 19, 85–95. https://doi.org/10.1080/17460441.2023.2266989.   
40. Branchini, B.R., Southworth, T.L., Fontaine, D.M., Kohrt, D., Florentine, C.M., and Grossel, M.J. (2018). A firefly luciferase Dual color bioluminescence reporter assay using two substrates to simultaneously monitor two gene expression events. Sci. Rep. 8, 5990. https://doi.org/10.1038/s41598-018-24278-2.   
41. Ni, Y., Rosier, B.J.H.M., van Aalen, E.A., Hanckmann, E.T.L., Biewenga, L., Pistikou, A.-M.M., Timmermans, B., Vu, C., Roos, S., Arts, R., et al. (2021). A plug-and-play platform of ratiometric bioluminescent sensors for homogeneous immunoassays. Nat. Commun. 12, 4586. https://doi.org/10.1038/s41467-021-24874-3.   
42. Yeh, H.-W., Wu, T., Chen, M., and Ai, H.-W. (2019). Identification of factors complicating bioluminescence imaging. Biochemistry 58, 1689–1697. https://doi.org/10.1021/acs.biochem.8b01303.   
43. Best, J.L., Amezcua, C.A., Mayr, B., Flechner, L., Murawsky, C.M., Emerson, B., Zor, T., Gardner, K.H., and Montminy, M. (2004). Identification of small-molecule antagonists that inhibit an activator: coactivator interaction. Proc. Natl. Acad. Sci. USA 101, 17622–17627. https://doi.org/10.1073/pnas.0406374101.   
44. Kleinovink, J.W., Mezzanotte, L., Zambito, G., Fransen, M.F., Cruz, L.J., Verbeek, J.S., Chan, A., Ossendorp, F., and Löwik, C. (2018). A dual-color bioluminescence reporter mouse for simultaneous in vivo imaging of T cell localization and function. Front. Immunol. 9, 3097. https://doi.org/10.3389/fimmu.2018.03097.   
45. Liu, S., Nyström, N.N., Kelly, J.J., Hamilton, A.M., Fu, Y., and Ronald, J.A. (2022). Molecular imaging reveals a high degree of cross-seeding of spontaneous metastases in a novel mouse model of synchronous bilateral breast cancer. Mol. Imaging Biol. 24, 104–114. https://doi.org/10.1007/s11307-021-01630-z.

46. Zambito, G., Hall, M.P., Wood, M.G., Gaspar, N., Ridwan, Y., Stellari, F.F., Shi, C., Kirkland, T.A., Encell, L.P., Löwik, C., et al. (2021). Red-shifted click beetle luciferase mutant expands the multicolor bioluminescent palette for deep tissue imaging. iScience 24, 101986. https://doi.org/10.1016/j.isci.2020.101986.   
47. Su, Y.C., Walker, J.R., Park, Y., Smith, T.P., Liu, L.X., Hall, M.P., Labanieh, L., Hurst, R., Wang, D.C., Encell, L.P., et al. (2020). Novel NanoLuc substrates enable bright two-population bioluminescence imaging in animals. Nat. Methods 17, 852–860. https://doi.org/10.1038/s41592-020-0889-6.   
48. Takai, A., Nakano, M., Saito, K., Haruno, R., Watanabe, T.M., Ohyanagi, T., Jin, T., Okada, Y., and Nagai, T. (2015). Expanded palette of Nano-lanterns for real-time multicolor luminescence imaging. Proc. Natl. Acad. Sci. USA 112, 4352–4356. https://doi.org/10.1073/pnas.1418468112.   
49. Marusyk, A., Janiszewska, M., and Polyak, K. (2020). Intratumor heterogeneity: the Rosetta Stone of therapy resistance. Cancer Cell 37, 471–484. https://doi.org/10.1016/j.ccell.2020.03.007.   
50. Kashyap, A., Rapsomaniki, M.A., Barros, V., Fomitcheva-Khartchenko, A., Martinelli, A.L., Rodriguez, A.F., Gabrani, M., Rosen-Zvi, M., and Kaigala, G. (2022). Quantification of tumor heterogeneity: from data acquisition to metric generation. Trends Biotechnol. 40, 647–676. https://doi.org/10.1016/j.tibtech.2021.11.006.   
51. Wang, L., Lee, D.J., Han, H., Zhao, L., Tsukamoto, H., Kim, Y.-I., Musicant, A.M., Parag-Sharma, K., Hu, X., Tseng, H.C., et al. (2021). Application of bioluminescence resonance energy transfer-based cell tracking approach in bone tissue engineering. J. Tissue Eng. 12, 2041731421995465. https://doi.org/10.1177/2041731421995465.

52. Hikita, T., Miyata, M., Watanabe, R., and Oneyama, C. (2020). In vivo imaging of long-term accumulation of cancer-derived exosomes using a BRET-based reporter. Sci. Rep. 10, 16616. https://doi.org/10.1038/s41598-020-73580-5.   
53. Boitet, M., Eun, H., Achek, A., Carla de Almeida Falcão, V., Delorme, V., and Grailhe, R. (2022). Biolum' RGB: A low-cost, versatile, and sensitive bioluminescence imaging instrument for a broad range of users. ACS Sens. 7, 2556–2566. https://doi.org/10.1021/acssensors.2c00457.   
54. Watson, J.L., Juergens, D., Bennett, N.R., Trippe, B.L., Yim, J., Eisenach, H.E., Ahern, W., Borst, A.J., Ragotte, R.J., Milles, L.F., et al. (2023). De novo design of protein structure and function with RFdiffusion. Nature 620, 1089–1100. https://doi.org/10.1038/s41586-023-06415-8.   
55. Krishna, R., Wang, J., Ahern, W., Sturmfels, P., Venkatesh, P., Kalvet, I., Lee, G.R., Morey-Burrows, F.S., Anishchenko, I., Humphreys, I.R., et al. (2024). Generalized biomolecular modeling and design with RoseTTAFold All-Atom. Science 384, eadl2528. https://doi.org/10.1126/science.adl2528.   
56. Dauparas, J., Lee, G.R., Pecoraro, R., An, L., Anishchenko, I., Glasscock, C., and Baker, D. (2023). Atomic context-conditioned protein sequence design using LigandMPNN. Preprint at bioRxiv. https://doi.org/10.1101/2023.12.22.573103.   
57. Klein, M.A., Lazarev, S., Gervasi, C., Cowan, C., Machleidt, T., and Friedman Ohana, R. (2023). Luciferase calibrants enable absolute quantitation of bioluminescence power. ACS Meas. Sci. Au 3, 496–503. https://doi.org/10.1021/acsmeasuresciau.3c00036.