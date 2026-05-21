# De novo design of luciferases using deep learning

https://doi.org/10.1038/s41586-023-05696-3

Received: 19 January 2022

Accepted: 3 January 2023

Published online: 22 February 2023

Open access

![](images/849b1d484295ded1fca7a88bf4d2f9f321e9bdafebc5e095e9f4aa122a70a7ff.jpg)

Check for updates

Andy Hsien-Wei Yeh $^{1,2,3,7}$ , Christoffer Norn $^{1,2,7}$ , Yakov Kipnis $^{1,2,4}$ , Doug Tischer $^{1,2}$ , Samuel J. Pellock $^{1,2}$ , Declan Evans $^{5}$ , Pengchen Ma $^{5,6}$ , Gyu Rie Lee $^{1,2}$ , Jason Z. Zhang $^{1,2}$ , Ivan Anishchenko $^{1,2}$ , Brian Coventry $^{1,2,4}$ , Longxing Cao $^{1,2}$ , Justas Dauparas $^{1,2}$ , Samer Halabiya $^{2}$ , Michelle DeWitt $^{2}$ , Lauren Carter $^{2}$ , K. N. Houk $^{5}$ & David Baker $^{1,2,4}$

De novo enzyme design has sought to introduce active sites and substrate-binding pockets that are predicted to catalyse a reaction of interest into geometrically compatible native scaffolds $^{1,2}$ , but has been limited by a lack of suitable protein structures and the complexity of native protein sequence–structure relationships. Here we describe a deep-learning-based ‘family-wide hallucination’ approach that generates large numbers of idealized protein structures containing diverse pocket shapes and designed sequences that encode them. We use these scaffolds to design artificial luciferases that selectively catalyse the oxidative chemiluminescence of the synthetic luciferin substrates diphenylterazine $^{3}$ and 2-deoxycoelenterazine. The designed active sites position an arginine guanidinium group adjacent to an anion that develops during the reaction in a binding pocket with high shape complementarity. For both luciferin substrates, we obtain designed luciferases with high selectivity; the most active of these is a small (13.9 kDa) and thermostable (with a melting temperature higher than 95 °C) enzyme that has a catalytic efficiency on diphenylterazine ( $k_{cat}/K_{m} = 10^{6} M^{-1} s^{-1}$ ) comparable to that of native luciferases, but a much higher substrate specificity. The creation of highly active and specific biocatalysts from scratch with broad applications in biomedicine is a key milestone for computational enzyme design, and our approach should enable generation of a wide range of luciferases and other enzymes.

Bioluminescent light produced by the enzymatic oxidation of a luciferin substrate by luciferases is widely used for bioassays and imaging in biomedical research. Because no excitation light source is needed, luminescent photons are produced in the dark; this results in higher sensitivity than fluorescence imaging in live animal models and in biological samples in which autofluorescence or phototoxicity is a concern $^{4,5}$ . However, the development of luciferases as molecular probes has lagged behind that of well-developed fluorescent protein toolkits for a number of reasons: (i) very few native luciferases have been identified $^{6,7}$ ; (ii) many of those that have been identified require multiple disulfide bonds to stabilize the structure and are therefore prone to misfolding in mammalian cells $^{8}$ ; (iii) most native luciferases do not recognize synthetic luciferins with more desirable photophysical properties $^{9}$ ; and (iv) multiplexed imaging to follow multiple processes in parallel using mutually orthogonal luciferase–luciferin pairs has been limited by the low substrate specificity of native luciferases $^{10,11}$ .

We sought to use de novo protein design to create luciferases that are small, highly stable, well-expressed in cells, specific for one substrate and need no cofactors to function. We chose a synthetic luciferin, diphenylterazine (DTZ), as the target substrate because of its high quantum yield, red-shifted emission $^{3}$ , favourable in vivo pharmacokinetics $^{12,13}$ and lack of required cofactors for light emission. Previous computational enzyme design efforts have primarily repurposed native protein scaffolds in the Protein Data Bank (PDB) $^{1,2}$ , but there are few native structures with binding pockets appropriate for DTZ, and the effects of sequence changes on native proteins can be unpredictable (designed helical bundles have also been used as enzyme scaffolds $^{14-16}$ , but these are limited in number and most do not have pockets that are suitable for DTZ binding). To circumvent these limitations, we set out to generate large numbers of small and stable protein scaffolds with pockets of the appropriate size and shape for DTZ, and with clear sequence–structure relationships to facilitate subsequent active-site incorporation. To identify protein folds that are capable of hosting such pockets, we first docked DTZ into 4,000 native small-molecule-binding proteins. We found that many nuclear transport factor 2 (NTF2)-like folds have binding pockets with appropriate shape complementarity and size for DTZ placement (pink dashes in Fig. 1e), and hence selected the NTF2-like superfamily as the target topology.

$^{1}$ Department of Biochemistry, University of Washington, Seattle, WA, USA. $^{2}$ Institute for Protein Design, University of Washington, Seattle, WA, USA. $^{3}$ Department of Biomolecular Engineering, University of California, Santa Cruz, CA, USA. $^{4}$ Howard Hughes Medical Institute, University of Washington, Seattle, WA, USA. $^{5}$ Department of Chemistry and Biochemistry, University of California, Los Angeles, CA, USA. $^{6}$ School of Chemistry, Xi'an Key Laboratory of Sustainable Energy Materials Chemistry, MOE Key Laboratory for Nonequilibrium Synthesis and Modulation of Condensed Matter, Xi'an Jiaotong University, Xi'an, China. $^{7}$ These authors contributed equally: Andy Hsien-Wei Yeh, Christoffer Norn. e-mail: hsyeh@ucsc.edu; dabaker@uw.edu

![](images/bfabef5262839561fa71c9b485fb048fe0084932f6f9d2c43a739048edd950c4.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["MCMC update"] --> B["Conserved"]
    B --> C["Variable"]
    C --> D["Neural network"]
    D --> E["Predicted structure"]
    E --> F["Final scaffold"]
    G["Loss function"] --> H["- Fold loss"]
    G --> I["- Hallucination"]
    H <--> E
    I <--> E
    J["×30,000"] --> E
```
</details>

![](images/4879c9353c09ab2537401216eb672cd10e0cbbc59b940e1810ff9bc564e6ed68.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["Ligand conformations"] -->|RifGen| B["Packing"]
    B -->|RifDock and design| C["Designed luciferases"]
    style A fill:#f9f,stroke:#333
    style B fill:#bbf,stroke:#333
    style C fill:#f96,stroke:#333
```
</details>

![](images/8b2866bf77ece22422e486650978f8192a273c5dd9f77c6b0d741f901188b708.jpg)  
Fig. 1 | Generation of idealized scaffolds and computational design of de novo luciferases. a, Family-wide hallucination. Sequences encoding proteins with the desired topology are optimized by Markov chain Monte Carlo (MCMC) sampling with a multicomponent loss function. Structurally conserved regions (peach) are evaluated on the basis of consistency with input residue–residue distance and orientation distributions obtained from 85 experimental structures of NTF2-like proteins, whereas variable non-ideal regions (teal) are evaluated on the basis of the confidence of predicted inter-residue geometries calculated as the KL divergence between network predictions and the background distribution. The sequence-space MCMC sampling incorporates both sequence changes and insertions and deletions (see Supplementary Methods) to guide the hallucinated sequence towards encoding structures with the desired folds. Hydrogen-bonding networks are incorporated into the designed structures to increase structural specificity. b–d, The design of luciferase active sites. b, Generation of luciferase   
substrate (DTZ) conformers. c, Generation of a Rotamer Interaction Field (RIF) to stabilize anionic DTZ and form hydrophobic packing interactions. d, Docking of the RIF into the hallucinated scaffolds, and optimization of substrate-scaffold interactions using position-specific score matrices (PSSM)-biased sequence design. e, Selection of the NTF2 topology. The RIF was docked into 4,000 native small-molecule-binding proteins, excluding proteins that bind the luciferin substrate using more than five loop residues. Most of the top hits were from the NTF2-like protein superfamily (pink dashes). Using the family-wide hallucination scaffold generation protocol, we generated 1,615 scaffolds and found that these yielded better predicted RIF binding energies than the native proteins. f,g, Our DL-optimized scaffolds sample more within the space of the native structures (f) and have stronger sequence-to-structure relationships (more confident Alphafold2 structure predictions) (g) than native or previous non-deep-learning energy-optimized scaffolds.

# Family-wide hallucination

Native NTF2 structures have a range of pocket sizes and shapes but also contain features that are not ideal, such as long loops that compromise stability. To create large numbers of ideal NTF2-like structures, we developed a deep-learning-based 'family-wide hallucination' approach that integrates unconstrained de novo design $^{17,18}$ and Rosetta sequence-design approaches $^{19}$ to enable the generation of an essentially unlimited number of proteins that have a desired fold (Fig. 1a). The family-wide hallucination approach used the de novo sequence and structure discovery capability of unconstrained protein hallucination $^{17,18}$ for loop and variable regions, and structure-guided sequence optimization for core regions. We used the trRosetta structure prediction neural network $^{20}$ , which is effective in identifying experimentally successful de-novo-designed proteins and hallucinating new globular proteins of diverse topologies. Starting from the sequences of 2,000 naturally occurring NTF2s, we carried out Monte Carlo searches in sequence space, at each step making a sequence change and predicting the structure using trRosetta. As the loss function guiding search, we used the confidence of the neural network in the predicted structure (as in our previous free hallucination study) supplemented with a topology-specific loss function over core residue pair geometries (see Supplementary Methods); in the loop regions, we also allowed the number of residues to vary,

# Article

which resulted in short near ideal loops. To further encode structural specificity, we incorporated buried, long-range hydrogen-bonding networks. The resulting 1,615 family-wide hallucinated NTF2 scaffolds provided more shape-complementary binding pockets for DTZ than did native small-molecule-binding proteins (Fig. 1e). This method samples protein backbones that are closer to native NTF2-like proteins (Fig. 1f) and that have better scaffold quality metrics than those produced in a previous non-deep-learning energy-based approach $^{21}$ (Fig. 1g).

# De novo design of luciferases for DTZ

Computational enzyme design generally starts from an ideal active site or theozyme consisting of protein functional groups surrounding the reaction transition state that is then matched into a set of existing scaffolds $^{1,2}$ . However, the detailed catalytic geometry of native marine luciferases is not well understood because only a handful of apo structures and no holo structures with luciferin substrates have been solved (at the time of this study) $^{22-24}$ . Both quantum chemistry calculations $^{25,26}$ and experimental data $^{27,28}$ suggest that the chemiluminescent reaction proceeds through an anionic species and that the polarity of the surroundings can substantially alter the free energy of the subsequent single-electron transfer (SET) process with triplet molecular oxygen ( $^{3}O_{2}$ ). Guided by these data (Extended Data Fig. 1), we sought to design a shape-complementary catalytic site that stabilizes the anionic state of DTZ and lowers the SET energy barrier, assuming that the downstream dioxetane light emitter thermolysis steps are spontaneous. To stabilize the anionic state, we focused on the placement of the positively charged guanidinium group of an arginine residue to stabilize the developing negative charge on the imidazopyrazinone group.

To computationally design such active sites into large numbers of hallucinated NTF2 scaffolds, we first generated an ensemble of anionic DTZ conformers (Fig. 1b). Next, around each conformer, we used the RifGen method $^{29,30}$ to enumerate rotamer interaction fields (RIFs) on three-dimensional grids consisting of millions of placements of amino acid side chains making hydrogen-bonding and nonpolar interactions with DTZ (Fig. 1c). An arginine guanidinium group was placed adjacent to the N1 atom of the imidazopyrazinone group to stabilize the negative charge. RifDock was then used to dock each DTZ conformer and associated RIF in the central cavity of each scaffold to maximize protein–DTZ interactions. An average of eight side-chain rotamers, including an arginine residue to stabilize the anionic imidazopyrazinone core, were positioned in each pocket (Supplementary Fig. 2a). For the top 50,000 docks with the most favourable side chain–DTZ interactions, we optimized the remainder of the sequence using RosettaDesign (Fig. 1d) for high-affinity binding to DTZ with a bias towards the naturally observed sequence variation to ensure foldability. During the design process, pre-defined hydrogen-bond networks (HBNets) in the scaffolds were kept intact for structural specificity and stability, and interactions of these HBNet side chains with DTZ were explicitly required in the RifDock step to ensure the preorganization of residues that are essential for catalysis. In the first sequence-design step, the identities of all RIF and HBNet residues were kept fixed, and the surrounding residues were optimized to hold the side chain–DTZ interactions in place and maintain structural specificity. In the second sequence-design step, the RIF residue identities (except the arginine) were also allowed to vary, as Rosetta can identify apolar and aromatic packing interactions that were missed in the RIF owing to binning effects. During sequence design, the scaffold backbone, side chains and DTZ substrate were allowed to relax in Cartesian space. After sequence optimization, the designs were filtered on the basis of ligand-binding energy, protein–ligand hydrogen bonds, shape complementarity and contact molecular surface, and 7,648 designs were selected and ordered as pooled oligos for experimental screening.

# Identification of active luciferases

Oligonucleotides encoding the two halves of each design were assembled into full-length genes and cloned into an Escherichia coli expression vector (see Supplementary Methods). A colony-based screening method was used to directly image active luciferase colonies from the library and the activities of selected clones were confirmed using a 96-well plate expression (Extended Data Fig. 2). Three active designs were identified; we refer to the most active of these as LuxSit (from the Latin lux sit, 'let light exist'), which at 117 residues (13.9 kDa) is, to our knowledge, smaller than any previously described luciferase. Biochemical analysis, including SDS-PAGE and size-exclusion chromatography (Fig. 2a,b and Extended Data Fig. 3), indicated that LuxSit is highly expressed in E. coli, soluble and monomeric. Circular dichroism (CD) spectroscopy showed a strong far-ultraviolet CD signature, suggesting an organized $\alpha$ - $\beta$ structure. CD melting experiments showed that the protein is not fully unfolded at $95^{\circ}\mathrm{C}$ , and that the full structure is regained when the temperature is dropped (Fig. 2c). Incubation of LuxSit with DTZ resulted in luminescence with an emission peak at around $480~\mathrm{nm}$ (Fig. 2d), consistent with the DTZ chemiluminescence spectrum. Although we were not able to determine the crystal structure of LuxSit, the structure predicted by AlphaFold2 (ref. [31]) is very close to the design model at the backbone level (root-mean-square deviation (RMSD) = 1.35 Å) and over the side chains interacting with the substrate (Fig. 2e). The designed LuxSit active site contains Tyr14-His98 and Asp18-Arg65 dyads, with the imidazole nitrogen atoms of His98 making hydrogen-bond interactions with Tyr14 and the O1 atom of DTZ (Fig. 2f). The centre of the Arg65 guanidinium cation is $4.2\AA$ from the N1 atom of DTZ and Asp18 forms a bidentate hydrogen bond to the guanidinium group and backbone N-H of Arg65 (Fig. 2g).

# De novo design of luciferases for h-CTZ

We next sought to apply the knowledge gained from designing LuxSit to create 2-deoxycoelenterazine (h-CTZ)-specific luciferases. Because the molecular shape of h-CTZ is different from that of DTZ, we created an additional set of NTF2 superfamily scaffolds (see Supplementary Methods) with matching pocket shapes and high model confidence (AlphaFold2-predicted local-distance difference test (pLDDT) > 92). We then installed catalytic sites in these scaffolds and designed the first shell-protein side chain–h-CTZ interactions using the histidine and arginine substrate interaction geometries that were most successful in the first round for DTZ. To design the remainder of the sequence, we used ProteinMPNN $^{32}$ , which can result in better stability, solubility and accuracy than RosettaDesign. After filtering on the basis of the AlphaFold2-predicted pLDDT, Cα RMSD, contact molecular surface and Rosetta-computed binding energies (see Supplementary Methods), we selected and experimentally expressed 46 designs in E. coli and identified 2 (HTZ3-D2 and HTZ3-G4) that had luciferase activity with the h-CTZ luciferin substrate. Both designs were highly soluble, monodisperse and monomeric, and the luciferase activities were of the same order of magnitude as LuxSit (Extended Data Fig. 4). The success rate increased from 3/7,648 to 2/46 sequences in the second round, probably owing to the knowledge of active-site geometry from the first round and the increased robustness of the ProteinMPNN method of sequence design.

# Optimization of luciferase activity

To better understand the contributions to the catalysis of LuxSit, the most active of our designs, we constructed a site-saturation mutagenesis (SSM) library in which each residue in the substrate-binding pocket was mutated to every other amino acid one at a time (see Supplementary Methods), and determined the effect of each mutation on luciferase activity. Figure 2f–i shows the amino acid preferences at key positions.

a   
![](images/1f97c5939c8ba05d4db33e886e103a8b48a5965dce2b67203a66cc760b5c82e9.jpg)

b   
![](images/e566157c751811264bd8040ed1f6db781811990d1436cda237bada6c3104e3fa.jpg)

<details>
<summary>line</summary>

| Retention volume (ml) | Normalized absorbance |
| --------------------- | --------------------- |
| 6                     | 0.0                   |
| 9                     | 0.0                   |
| 12                    | 0.0                   |
| 15                    | 1.0                   |
| 18                    | 0.0                   |
</details>

c

![](images/e9f887337be71a7a9a9e14c502d71579121eb9886a61b21b1f11670ce150e352.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | 25 °C | 95 °C | Cooled to 25 °C |
| --------------- | ----- | ----- | --------------- |
| 200             | 20    | 10    | -8              |
| 220             | -10   | -10   | -12             |
| 240             | -5    | -5    | -10             |
| 260             | 0     | 0     | -8              |
</details>

d

![](images/71e1e42896e775a1f88beab691c3e461eefb7328a577afe7dc0a44c36a560c82.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | +LuxSit | -LuxSit |
| --------------- | ------- | ------- |
| 300             | 0       | 0       |
| 400             | 0       | 0       |
| 500             | 100     | 0       |
| 600             | 20      | 0       |
| 700             | 0       | 0       |
</details>

e   
![](images/1b215a929be83d12241803cfcc3b027433deb261ff79c4201f6db92cdf1760c1.jpg)

<details>
<summary>text_image</summary>

Backbone RMSD = 1.35 Å
180°
</details>

f   
![](images/214444f79338f4c7ce0fc1963e3df4791f1dabdff330a33601a365ba606f78f6.jpg)

<details>
<summary>chemical</summary>

Molecular interaction diagram showing hydrogen bonding between a ligand and a phenyl group (Y14)
</details>

![](images/89bf30001d9f22e4dd71d51deb164f2fd8857a36db442c414d09eced0a55c52b.jpg)

h   
![](images/bf1519fe6d1d9592d6116c840bfc212dea1927b983c889e29bd87f7250097bed.jpg)

<details>
<summary>chemical</summary>

Molecular structure diagram showing labeled amino acid residues (F13, F49, W100, W38)
</details>

![](images/e79a0ed2b3f0df7dd646ee9940dc10a95f916abbe9d0e86d089a0be5132d4044.jpg)

<details>
<summary>bar</summary>

| Group | Normalized activity |
|-------|---------------------|
| 13    | 1.0                 |
| 38    | 0.5                 |
| 49    | 1.0                 |
| 100   | 0.5                 |
</details>

g   
![](images/485813e33211fb1a845de569f0cc4330ef100db8ea7364cf38263b9919eaab0c.jpg)

<details>
<summary>chemical</summary>

Molecular interaction diagram showing N1, R65, and D18 residues in a protein-ligand binding site
</details>

![](images/3fa4b7a9a5d4866d709032fca17cda8261afb7f66a09f370bdec8ab991b2d671.jpg)

i   
![](images/88636ffe3eb73a27dbda2d136f685f3cf0820a81c6ddc27d43a1270cef233d3e.jpg)

<details>
<summary>chemical</summary>

Molecular structure diagram showing labeled amino acid residues (e.g., L17, V81, I35) in a protein-ligand binding site
</details>

![](images/22db3114eabb2dd19411301dce91c2c98ef08a22a020079b336db61bef0e6f4a.jpg)

<details>
<summary>bar</summary>

| Sample | Normalized activity |
|--------|---------------------|
| 17     | 0.5                 |
| 35     | 0.6                 |
| 81     | 0.8                 |
| 83     | 0.6                 |
| 94     | 0.5                 |
| 96     | 0.8                 |
| 110    | 0.7                 |
| 112    | 0.6                 |
</details>

Fig. 2 | Biophysical characterization of LuxSit. a, Coomassie-stained SDS-PAGE of purified recombinant LuxSit from E. coli (for gel source data, see Supplementary Fig. 1). b, Size-exclusion chromatography of purified LuxSit suggests monodispersed and monomeric properties. c, Far-ultraviolet CD spectra at 25 °C (black), 95 °C (red) and cooled back to 25 °C (green). Insert, CD melting curve of LuxSit at 220 nm. MRE, molar residue ellipticity. d, Luminescence emission spectra of DTZ in the presence (blue) and absence (green) of LuxSit. e, Structural alignment of the design model (blue) and AlphaFold2-predicted model (grey), which are in close agreement at both the backbone (left) and the   
side-chain (right) level. f–i, Site-saturation mutagenesis of substrate-interacting residues. Magnified views (left) of designed (blue) and AlphaFold2 (grey) models at the side-chain level, illustrating the designed enzyme–substrate interactions of Tyr14–His98 core HBNet (f), Asp18–Arg65 dyad (g), π-stacking (h) and hydrophobic packing (i) residues. Sequence profiles (right) are scaled by the activities of different sequence variants: (activity for the indicated amino acid)/(sum of activities over all tested amino acids at the indicated position). A96M and M110V substitutions with increased activity are highlighted in pink.

Arg65 is highly conserved (Fig. 2g), and its dyad partner Asp18 can only be mutated to Glu (which reduces activity), suggesting that the carboxylate–Arg65 hydrogen bond is important for luciferase activity. In the Tyr14–His98 dyad (Fig. 2f), Tyr14 can be substituted with Asp and Glu, and His98 can be replaced with Asn. As all active variants had hydrogen-bond donors and acceptors at these positions, the dyads might help to mediate the electron and proton transfer required for luminescence. Hydrophobic (Fig. 2i) and π-stacking (Fig. 2h) residues at the binding interface tolerate other aromatic or aliphatic substitutions and generally prefer the amino acid in the original design, consistent with model-based affinity predictions of mutational effects (Extended Data Fig. 5). The A96M and M110V mutants (highlighted in pink) increase activity by 16-fold and 19-fold, respectively, over LuxSit (Supplementary

Table 1). Optimization guided by these results yielded LuxSit-f (A96M/M110V), with a flash-type emission kinetic, and LuxSit-i (R60S/A96L/M110V), with a photon flux more than 100-fold higher than that of LuxSit (Extended Data Fig. 6). Overall, the active-site-saturation mutagenesis results support the design model, with the Tyr14–His98 and Asp18–Arg65 dyads having key roles in catalysis and the substrate-binding pocket largely conserved.

The most active catalysts, LuxSit-i (Extended Data Fig. 3b,e,h) and LuxSit-f (Extended Data Fig. 3c,f,i), were both expressed solubly in E. coli at high levels and are monomeric (some dimerization was observed at the high protein concentration; Extended Data Fig. 3l) and thermostable (Extended Data Fig. 3j,k). Similar to native luciferases that use CTZ, the apparent Michaelis constants ( $K_{m}$ ) of both LuxSit-i and

a   
![](images/a4b2c93ec5ece49f7f5d4d1dca3605657d311bb9f6cc046a7bf0bfd58258c8c0.jpg)

<details>
<summary>line</summary>

| Concentration (μM) | LuxSit-i (x10⁻²) | LuxSit-f (x10⁻²) | LuxSit (x10⁻²) |
| ------------------ | ---------------- | ---------------- | -------------- |
| 0                  | ~8               | ~2               | ~0             |
| 5                  | ~22              | ~6               | ~0             |
| 10                 | ~28              | ~10              | ~0             |
| 20                 | ~32              | ~14              | ~0             |
| 50                 | ~34              | ~16              | ~0             |
</details>

b   
![](images/82be9d6b39d929388b61731eb9bb55b40cce45316e2139a66642ce797d440c5e.jpg)

<details>
<summary>natural_image</summary>

Thermal imaging of a microfluidic device showing heat distribution with color gradient from pink to red (no text or symbols)
</details>

C   
![](images/f3e740d075ee2b3fd402d62221841a7a865b3424cb30b1401a3c69bc8730937a.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy images showing cellular structures with fluorescence (left) and luminescence (right) channels, no text or symbols present.
</details>

Fig. 3 | Characterization of de novo luciferase activity in vitro and in human cells. a, Substrate concentration dependence of LuxSit, LuxSit-f and LuxSit-i activity. Numbers indicate the signal-to-background (S/N) ratio at $V_{max}$ (photon s $^{-1}$ molecule $^{-1}$ ). Data are mean ± s.d. (n = 3). b, Luminescence images acquired by a BioRad Imager (top) or an Apple iPhone 8 camera (bottom). Tubes from left to right: DTZ only; DTZ plus 100 nM purified LuxSit; and DTZ plus 100 nM purified LuxSit-i, showing the high efficiency of photon production. c, Fluorescence and luminescence microscopic images of live HEK293T cells transiently expressing LuxSit-i-mTagBFP2; LuxSit-i activity can be detected at single-cell resolution. Left, fluorescence channel representing the mTagBFP2 signal. Right, total luminescence photons were collected during a course of a 10-s exposure without excitation light, immediately after adding 25 $\mu$ M DTZ. Insets, negative control, untransfected cells with DTZ. Scale bars, 20 $\mu$ m; 40× magnification.

LuxSit-f are in the low-micromolar range (Fig. 3a) and the luminescent signal decays over time owing to fast catalytic turnover (Extended Data Fig. 7a). LuxSit-i is a very efficient enzyme, with a catalytic efficiency $(k_{\mathrm{cat}} / K_{\mathrm{m}})$ of $10^{6}\mathrm{M}^{-1}\mathrm{s}^{-1}$ . The luminescence signal is readily visible to the naked eye (Fig. 3b), and the photon flux (photons per second) is $38\%$ greater than that of the native Renilla reniformis luciferase (RLuc) (Supplementary Table 2). The DTZ luminescent reaction catalysed by LuxSit-i is pH-dependent (Extended Data Fig. 7b), consistent with the proposed mechanism. We used a combination of density functional theory (DFT) calculations and molecular dynamics (MD) simulations to investigate the basis for LuxSit activity in more detail; the results support the anion-stabilization mechanism (Extended Data Fig. 8a and Supplementary Fig. 3a) and suggest that LuxSit-i provides better DTZ transition-state charge stabilization than LuxSit (Extended Data Fig. 8b).

# Cell imaging and multiplexed bioassay

As luciferases are commonly used genetic tags and reporters for cell biological studies, we evaluated the expression and function of LuxSit-i in live mammalian cells. HEK293T cells expressing LuxSit-i-mTagBFP2 showed DTZ-specific luminescence (Fig. 3c), which was maintained after targeting of LuxSit-i-mTagBFP2 to the nucleus, membrane and mitochondria (Extended Data Fig. 9). Native and previously engineered luciferases are quite promiscuous, with activity on many luciferin substrates (Fig. 4ac and Supplementary Fig. 4); this is possibly a result of their large and open pockets (a luciferase with high specificity to one luciferin substrate has been difficult to control even with extensive directed evolution $^{33,34}$ ). By contrast, LuxSit-i exhibited exquisite specificity for its target luciferin, with 50-fold selectivity for DTZ over bis-CTZ (which differs only in one benzylic carbon; MD simulations suggest that this arises from greater transition-state shape complementarity (Extended Data Fig. 8b,c and Supplementary Fig. 3b,c)), 28-fold selectivity over 8pyDTZ (differing only in one nitrogen atom) and more than 100-fold selectivity over other luciferin substrates (Fig. 4b). One of our active design for h-CTZ (HTZ3-G4) was also highly specific for its target substrate (Fig. 4c and Extended Data Fig. 4d). Overall, the specificity of our designed luciferases is much greater than that of native luciferases $^{35,36}$ or previously engineered luciferases $^{37}$ (Supplementary Table 5).

We reasoned that the high substrate specificity of LuxSit-i could allow the multiplexing of luminescent reporters through substrate-specific or spectrally resolved luminescent signals (Fig. 4d and Extended Data Fig. 10a,b). To investigate this possibility, we placed LuxSit-i downstream of the NF-κB response element and RLuc downstream of the cAMP response element (Fig. 4e). The addition of activators (TNF) of the NF-κB signaling pathway resulted in luminescence when cells were incubated with DTZ, while the luminescence of PP-CTZ (the substrate of RLuc) was observed only when the cAMP-PKA pathway was activated (Fig. 4f). Because DTZ and PP-CTZ emit luminescence at different wavelengths, they can in principle be combined and the two signals can be deconvoluted through spectral analysis. Indeed, we observed that activating the NF-κB signaling resulted in luminescence at the DTZ wavelength, while the addition of cAMP-PKA pathway activators (FSK) generated luminescence at the PP-CTZ wavelength, allowing us to simultaneously assess the activation of the two signaling pathways in the same sample with either cell lysates (Fig. 4g) or intact HEK293T cells (Extended Data Fig. 10c–e) by providing both substrates together. Thus, the high substrate specificity of LuxSit-i enables multiplexed reporting of diverse cellular responses.

# Conclusion

Computational enzyme design has been constrained by the number of available scaffolds, which limits the extent to which catalytic configurations and enzyme–substrate shape complementarity can be achieved $^{14-16}$ . The use of deep learning to produce large numbers of de-novo-designed scaffolds here eliminates this restriction, and the more accurate RoseTTAfold (ref. ${}^{38}$ ) and AlphaFold2 (ref. ${}^{31}$ ) should enable protein scaffolds to be generated even more effectively through family-wide hallucination and other approaches $^{18,39}$ . The diversity of shapes and sizes of scaffold pockets enabled us to consider a range of catalytic geometries and to maximize reaction intermediate–enzyme shape complementarity; to our knowledge, no native luciferases have folds similar to LuxSit, and the enzyme has high specificity for a fully synthetic luciferin substrate that does not exist in nature. With the incorporation of three substitutions that provide a more complementary pocket to stabilize the transition state, LuxSit-i has higher activity than any previous de-novo-designed enzyme, with a $k_{cat}/K_{m}$ ( $10^{6} M^{-1} s^{-1}$ ) in the range of native luciferases. This is a notable advance for computational enzyme design, as tens of rounds of directed evolution were required to obtain catalytic efficiencies in this range for a designed retroaldolase, and the structure was remodelled considerably $^{40}$ ; by contrast, the predicted differences in ligand–side-chain interactions between LuxSit and LuxSit-i are very subtle (Supplementary Fig. 2b; achieving such high activities directly from the computer remains a challenge in computational enzyme design). The small size, stability and robust folding of LuxSit-i makes it well-suited in luciferase fusions to proteins of interest and as a genetic tag for capacity-limited viral vectors. On the basic science side, the small size, simplicity and high activity of LuxSit-i make it an excellent model system for computational and experimental studies of luciferase catalytic mechanism. Extending the approach used here to create similarly specific luciferases for synthetic luciferin substrates beyond DTZ and h-CTZ would considerably extend the multiplexing opportunities illustrated in Fig. 4 (particularly with the recent advances in microscopy $^{41}$ ), and enable a new generation of multiplexed luminescent toolkits. More generally, our family-wide hallucination method opens up an almost unlimited number of scaffold possibilities for substrate binding and catalytic residue placement, which is particularly important when the reaction mechanism and how to promote it are not completely understood: many alternative structural and catalytic hypotheses can be readily enumerated with shape and chemically complementary binding pockets but different catalytic residue placements. Although luciferases are unique in catalysing the emission of light, the chemical transformation of substrates into products is common to all enzymes, and the approach developed here should be readily applicable to a wide variety of chemical reactions.

![](images/182326aeab910cbafdd7b8f974ee78d5a43c55572f0499bbff300082e7968118.jpg)

![](images/7b24b1803d36cc570a7c37cdc8608ee228e0657694bcca0fdc074d6d5d028a43.jpg)

<details>
<summary>bar_line</summary>

| Wavelength (nm) | Normalized Luminescence (%) |
| --------------- | --------------------------- |
| 300             | 0                           |
| 400             | 100                         |
| 500             | 100                         |
| 600             | 20                          |
| 700             | 0                           |
</details>

e   
![](images/fb06f3bc418335f259802ec781009e9662edffd5ea1f221e35845ff8ec30f652.jpg)

![](images/017a533dddc844f45b5316165efde3df3e887133ede05c20946a7f7471a60cef.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | RLuc-PP-CTZ | LuxSit-i-DTZ | RLuc-DTZ | LuxSit-i-PP-CTZ |
| --------------- | ----------- | ------------ | -------- | ---------------- |
| 300             | 0           | 0            | 0        | 0                |
| 400             | 100         | 0            | 0        | 0                |
| 500             | 0           | 100          | 0        | 0                |
| 600             | 0           | 20           | 0        | 0                |
| 700             | 0           | 0            | 0        | 0                |
</details>

Fig. 4 | High substrate specificity of de novo luciferases allows multiplexed bioassay. a, Chemical structures of coelenterazine substrate analogues. b, Normalized activity of LuxSit-i on selected luciferin substrates. Luminescence image (top) and signal quantification (bottom) of the indicated substrate in the presence of 100 nM LuxSit-i. LuxSit-i has high specificity for the design target substrate, DTZ. c, Heat map visualization of the substrate specificity of LuxSit-i; Renilla luciferase (RLuc); Gaussia luciferase (GLuc); engineered NLuc from Oplophorus luciferase; and the de novo luciferase (HTZ3-G4) designed for h-CTZ. The heat map shows the luminescence for each enzyme on each substrate; values are normalized on a per-enzyme basis to the highest signal for that enzyme over all substrates. d, The luminescence emission spectrum of LuxSit-i-DTZ (green) and RLuc-PP-CTZ (purple) can be spectrally resolved by 528/20 and 390/35 filters (shown in dashed bars) and only recognize the cognate substrate. e, Schematic of the multiplex luciferase assay. HEK293T cells   
transiently transfected with CRE-RLuc, NF- $\kappa$ B-LuxSit-i and CMV-CyOFP plasmids were treated with either forskolin (FSK) or human tumour necrosis factor (TNF) to induce the expression of labelled luciferases. f,g, Luminescence signals from cells can be measured under either substrate-resolved or spectrally resolved methods by a plate reader. f, For the substrate-resolved method, luminescence intensity was recorded without a filter after adding either PP-CTZ or DTZ. g, For the spectrally resolved method, both PP-CTZ and DTZ were added, and the signals were acquired using 528/20 and 390/35 filters simultaneously. In f and g, the bottom panel indicates the addition of FSK or TNF. Luminescence signals were acquired from the lysate of 15,000 cells in CelLytic M reagent, and the CyOFP fluorescence signal was used to normalize cell numbers and transfection efficiencies. All data were normalized to the corresponding non-stimulated control. Data are mean $\pm$ s.d. (n = 3).

# Online content

Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at https://doi.org/10.1038/s41586-023-05696-3.

# Article

2. Rothlisberger, D. et al. Kemp elimination catalysts by computational enzyme design. Nature 453, 190–195 (2008).   
3. Yeh, H. W. et al. Red-shifted luciferase–luciferin pairs for enhanced bioluminescence imaging. Nat. Methods 14, 971–974 (2017).   
4. Love, A. C. & Prescher, J. A. Seeing (and using) the light: recent developments in bioluminescence technology. Cell Chem. Biol. 27, 904–920 (2020).   
5. Syed, A. J. & Anderson, J. C. Applications of bioluminescence in biotechnology and beyond. Chem. Soc. Rev. 50, 5668–5705 (2021).   
6. Yeh, H.-W. & Ai, H.-W. Development and applications of bioluminescent and chemiluminescent reporters and biosensors. Annu. Rev. Anal. Chem. 12, 129–150 (2019).   
7. Zambito, G., Chawda, C. & Mezzanotte, L. Emerging tools for bioluminescence imaging. Curr. Opin. Chem. Biol. 63, 86–94 (2021).   
8. Markova, S. V., Larionova, M. D. & Vysotski, E. S. Shining light on the secreted luciferases of marine copepods: current knowledge and applications. Photochem. Photobiol. 95, 705–721 (2019).   
9. Jiang, T. Y., Du, L. P. & Li, M. Y. Lighting up bioluminescence with coelenterazine: strategies and applications. Photochem. Photobiol. Sci. 15, 466–480 (2016).   
10. Michelini, E. et al. Spectral-resolved gene technology for multiplexed bioluminescence and high-content screening. Anal. Chem. 80, 260–267 (2008).   
11. Rathbun, C. M. et al. Parallel screening for rapid identification of orthogonal bioluminescent tools. ACS Cent. Sci. 3, 1254–1261 (2017).   
12. Yeh, H.-W., Wu, T., Chen, M. & Ai, H.-W. Identification of factors complicating bioluminescence imaging. Biochemistry 58, 1689–1697 (2019).   
13. Su, Y. C. et al. Novel NanoLuc substrates enable bright two-population bioluminescence imaging in animals. Nat. Methods 17, 852–860 (2020).   
14. Lombardi, A., Pirro, F., Maglio, O., Chino, M. & DeGrado, W. F. De novo design of four-helix bundle metalloproteins: one scaffold, diverse reactivities. Acc. Chem. Res. 52, 1148–1159 (2019).   
15. Chino, M. et al. Artificial diiron enzymes with a de novo designed four-helix bundle structure. Eur. J. Inorg. Chem. 2015, 3352–3352 (2015).   
16. Basler, S. et al. Efficient Lewis acid catalysis of an abiological reaction in a de novo protein scaffold. Nat. Chem. 13, 231–235 (2021).   
17. Anishchenko, I. et al. De novo protein design by deep network hallucination. Nature 600, 547–552 (2021).   
18. Wang, J. et al. Scaffolding protein functional sites using deep learning. Science 377, 387–394 (2022).   
19. Norn, C. et al. Protein sequence design by conformational landscape optimization. Proc. Natl Acad. Sci. USA. 118, e2017228118 (2021).   
20. Yang, J. Y. et al. Improved protein structure prediction using predicted interresidue orientations. Proc. Natl Acad. Sci. USA 117, 1496–1503 (2020).   
21. Basanta, B. et al. An enumerative algorithm for de novo design of proteins with diverse pocket structures. Proc. Natl Acad. Sci. USA 117, 22135–22145 (2020).   
22. Loening, A. M., Fenn, T. D. & Gambhir, S. S. Crystal structures of the luciferase and green fluorescent protein from Renilla reniformis. J. Mol. Biol. 374, 1017–1028 (2007).   
23. Tomabechi, Y. et al. Crystal structure of nanoKAZ: the mutated 19 kDa component of Oplophorus luciferase catalyzing the bioluminescent reaction with coelenterazine. Biochem. Biophys. Res. Commun. 470, 88–93 (2016).   
24. Wu, N. et al. Solution structure of Gaussia luciferase with five disulfide bonds and identification of a putative coelenterazine binding cavity by heteronuclear NMR. Sci. Rep. 10, 20069 (2020).   
25. Ding, B. W. & Liu, Y. J. Bioluminescence of firefly squid via mechanism of single electron-transfer oxygenation and charge-transfer-induced luminescence. J. Am. Chem. Soc. 139, 1106–1119 (2017).

26. Isobe, H., Yamanaka, S., Kuramitsu, S. & Yamaguchi, K. Regulation mechanism of spin-orbit coupling in charge-transfer-induced luminescence of imidazopyrazinone derivatives. J. Am. Chem. Soc. 130, 132–149 (2008).   
27. Kondo, H. et al. Substituent effects on the kinetics for the chemiluminescence reaction of 6-arylimidazo[1,2-a]pyrazin-3(7H)-ones (Cypridina luciferin analogues): support for the single electron transfer (SET)-oxygenation mechanism with triplet molecular oxygen. Tetrahedron Lett. 46, T701–T704 (2005).   
28. Branchini, B. R. et al. Experimental support for a single electron-transfer oxidation mechanism in firefly bioluminescence. J. Am. Chem. Soc. 137, 7592–7595 (2015).   
29. Dou, J. Y. et al. De novo design of a fluorescence-activating $\beta$ -barrel. Nature 561, 485–491 (2018).   
30. Cao, L. et al. Design of protein-binding proteins from the target structure alone. Nature 605, 551–560 (2022).   
31. Jumper, J. et al. Highly accurate protein structure prediction with AlphaFold. Nature 596, 583–589 (2021).   
32. Dauparas, J. et al. Robust deep learning-based protein sequence design using ProteinMPNN. Science 378, 49–56 (2022).   
33. Yeh, H.-W. et al. ATP-independent bioluminescent reporter variants to improve in vivo imaging. ACS Chem. Biol. 14, 959–965 (2019).   
34. Xiong, Y. et al. Engineered amber-emitting nano luciferase and its use for immunobioluminescence imaging in vivo. J. Am. Chem. Soc. 144, 14101–14111 (2022).   
35. Bhaumik, S. & Gambhir, S. S. Optical imaging of Renilla luciferase reporter gene expression in living mice. Proc. Natl Acad. Sci. USA 99, 377–382 (2002).   
36. Szent-Gyorgyi, C., Ballou, B. T., Dagnal, E. & Bryan, B. Cloning and characterization of new bioluminescent proteins. In Proc. SPIE 3600, Biomedical Imaging: Reporters, Dyes, and Instrumentation (eds. Bornhop, D. J., Contag, C. H. & Sevick-Muraca, E. M.) https://doi.org/10.1117/12.351015 (SPIE, 1999).   
37. Hall, M. P. et al. Engineered luciferase reporter from a deep sea shrimp utilizing a novel imidazopyrazinone substrate. ACS Chem. Biol. 7, 1848–1857 (2012).   
38. Baek, M. et al. Accurate prediction of protein structures and interactions using a three-track neural network. Science 373, 871-+ (2021).   
39. Wicky, B. I. M. et al. Hallucinating symmetric protein assemblies. Science 378, 56–61 (2022).   
40. Giger, L. et al. Evolution of a designed retro-aldolase leads to complete active site remodeling. Nat. Chem. Biol. 9, 494–498 (2013).   
41. Yao, Z. et al. Multiplexed bioluminescence microscopy via phasor analysis. Nat. Methods 19, 893–898 (2022).

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

![](images/2bc18f603bc8dab0fc023051255fc8b5a398abf424cbb843a022279c0998e56d.jpg)

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate

credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2023

# Reporting summary

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.

# Data availability

Source data for Figs. 2–4 are available online. The gene sequence for LuxSit-i has been deposited to GenBank under the accession number OP820699. See Supplementary Data for design models of LuxSit and LuxSit-i. Codon-optimized plasmids encoding LuxSit-i for bacterial and mammalian expression are available through Addgene. Source data are provided with this paper.

# Code availability

The Rosetta macromolecular modelling suite (https://www.rosettacommons.org) is freely available to academic and non-commercial users. Commercial licences for the suite are available through the University of Washington Technology Transfer Office. The source code for RIF docking implementation is freely available at https://github.com/rifdock/rifdock. All relevant scripts and an accompanying Jupiter notebook for family-wide hallucination scaffold generation are available here: https://files.ipd.uw.edu/pub/luxSit/scaffold\_generation.tar.gz. All generated scaffolds are available here: https://files.ipd.uw.edu/pub/luxSit/scaffolds.tar.gz. Computational design scripts for the luciferase libraries are available here: https://files.ipd.uw.edu/pub/luxSit/luciferase\_designs\_methods.zip.

Acknowledgements We thank B. Wicky and R. Kibler for assistance on CD measurements; X. Li for help with mass spectrometry analysis of proteins; D. Feldman for the initial investigation of cell imaging; L. Milles for optimizing the golden gate assembly protocol; and the National Natural Science Foundation of China (22103060) for providing computational resources that were used in quantum mechanics and MD simulations. Some figure panels were partially created with BioRender.com (Fig. 4e and Extended Data Figs. 2 and 10c). Research reported in this publication was partially supported by the National Institute of Biomedical Imaging and Bioengineering of the National Institutes of Health under award number K99EB031913. The content is solely the responsibility of the authors and does not necessarily represent the official views of the National Institutes of Health. We acknowledge funding from the Howard Hughes Medical Institute (Y.K., B.C. and D.B.); the Henrietta and Aubrey Davis Endowed Professorship in the University of Washington Department of Biochemistry (D.B.); the NIH Pathway to Independence Award (A.H.-W.Y., K99EB031913); the United World Antiviral Research Network (UWARN) (one of the Centers for Research in Emerging Infectious Diseases; CREIDs) NIAID 1 U01 AI151698-01 (D.B. and A.H.-W.Y.); the Audacious Project at the Institute for Protein Design (D.B. and A.H.-W.Y.); the Open Philanthropy Project Improving Protein Design Fund (D.B.); the Novo Nordisk Foundation (C.N., NNF18OC0030446), a Washington Research Foundation Fellowship (S.P.); E. and W. Schmidt, by recommendation of the Schmidt Futures program (D.T., G.R.L., J.Z.Z., L.C., S.H., M.D., L.C. and D.B.); and the National Science Foundation (K.N.H., D.E. and P.M., CHE-1764328, and OCI-1053575 to XSEDE).

Author contributions D.B. supervised this work. A.H.-W.Y. conceived the project and performed the experimental characterization. A.H.-W.Y., Y.K. and C.N. conceptualized and investigated the initial design strategies and A.H.-W.Y. performed the computational design of luciferases. C.N. conceptualized and implemented the family-wide hallucination pipeline. C.N., D.T., S.J.P. and I.A. performed the scaffold design. S.J.P. performed the ProteinMPNN sequence design of NTF2 scaffolds. K.N.H. mentored D.E. and P.M. for MD and quantum mechanics calculations and contributed to the writing of the mechanistic parts of the manuscript. G.R.L. developed the computational SSM simulation. J.Z.Z. prepared mammalian cells and performed microscopy imaging. B.C. and L.C. integrated the tuning file function into RifDock. J.D. developed ProteinMPNN. S.H. helped assemble the designed library. M.D. and L.C. assisted with protein expression and purification. A.H.-W.Y., C.N. and D.B. wrote the initial manuscript. All authors discussed the results and contributed to the final manuscript.

Competing interests A.H.-W.Y., C.N., Y.K., D.T., S.J.P., I.A. and D.B. are co-inventors in several provisional patent applications (application numbers 63/300171, 63/300178, 63/381922 and 63/381924 submitted by the University of Washington) covering the de novo luciferases and protein scaffolds described in this Article. A.H.-W.Y., C.N., J.Z. and D.B. are stockholders of Monod Bio, a company that aims to develop the inventions described in this manuscript. The remaining authors declare no competing interests.

# Additional information

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41586-023-05696-3.

Correspondence and requests for materials should be addressed to Andy Hsien-Wei Yeh or David Baker.

Peer review information Nature thanks the anonymous reviewers for their contribution to the peer review of this work. Peer reviewer reports are available.

Reprints and permissions information is available at http://www.nature.com/reprints.

Extended Data Fig. 1 | Proposed catalytic mechanism of coelenterazine-utilizing luciferases. Density functional theory (DFT) calculation suggested that the formation of an anionic state is the essential electron source for the activation of triplet oxygen ( $^{3}\text{O}_{2}$ ). Supported by both theoretical $^{25,26}$ and experimental evidence $^{27,28}$ , the next oxygenation process is likely through a single-electron transfer (SET) mechanism in which the surrounding reaction field could highly influence the change of Gibbs free energy ( $\Delta G_{\text{SET}}$ ). Finally, the thermolysis of a dioxetane light emitter intermediate can produce photons via the mechanism of gradually reversible charge-transfer-induced luminescence

(GRCTIL), which is generally exergonic. As all the historical pieces of evidence are based on calculations in the virtual solvents or chemiluminescence in ideal organic solvents, the detailed mechanism of a luciferase-catalysed luminescence reaction has remained unclear. We proposed that the key step of the enzyme is to promote the formation of an anionic state and create a suitable environment to facilitate efficient SET. Hence, the goal of this study is to design an enzyme reaction field surrounding the substrate to stabilize the anionic substrate state and alter the local proton activity, solvent polarity, and hydrophobicity for the efficient activation of ${}^{3}O_{2}$ .

![](images/2eec40ddd8bae1476fd549dfcfdc39f4499c7fb25fc4be69e65196059e973bf9.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["OligoArray"] --> B["Gene Assembly & Cloning"]
    B --> C["Library Transformation"]
    C --> D["Spray Luciferin"]
    D --> E["Colony Imaging"]
    E --> F["Confirm Activity"]
    F --> G["Plasmid Extraction"]
    G --> H["Sequecing"]
    H --> I["Computational Design"]
    I --> J["OligoArray"]
    K["Decomposition"] --> L["PCR Mutagenesis"]
    L --> M["Luciferase Colony-based Screening"]
    M --> N["Discard Inactive Enzymes"]
    N --> O["Parasimetry Analysis"]
    O --> P["Final Analysis"]
```
</details>

Extended Data Fig. 2 | Schematic representation of colony-based luciferase screening. Computationally designed DNA sequences were purchased in an oligo array, where the fragments were amplified by PCR, assembled, and ligated into a pBAD bacterial expression vector. The plasmid library was used to transform DH10B cells. Each colony grown on the LB agar plate represented one luciferase design. The plates were sprayed with DTZ solution and imaged to identify active colonies using a ChemiDoc imager. Selected colonies were   
inoculated in 96-well plates, expressed, and purified to confirm individual luciferase activity. Plasmids can then be individually sequenced to point out active design models that provide insights into the design principle and enzyme functions or can be subjected to random mutagenesis for further evolution. Insert: three luciferases were identified from this screening. We refer to the most active and DTZ-specific luciferase as “LuxSit”.

a   
![](images/193a8c0057c682ab1abf561c6463140746772d1daeb11eefe83ee5c9e0cb0cdc.jpg)

<details>
<summary>text_image</summary>

1 2 3 4 5 6 7 8
250
150
100
75
50
37
25
20
15
10
kDa
</details>

b   
![](images/5e2724e75050d0d078080b8fb82280fb1b79fb37c605ffaa0f3a51e11114ea47.jpg)

<details>
<summary>text_image</summary>

250
150
100
75
50
37
25
20
15
10
kDa
</details>

C   
![](images/26ec31462195652ce7069b557fe4f2b61dffa317b5506b5eabba86c616e7326f.jpg)

<details>
<summary>text_image</summary>

1 2 3 4 5 6 7 8
250
150
100
75
50
37
25
20
15
10
kDa
</details>

d   
![](images/8e16b9832bc8b4fe4c1489e3b0b07eb9358fe366a472d3d83336cd60221bf27d.jpg)

<details>
<summary>line</summary>

| Retention volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 6                     | 0.0                   |
| 8                     | 0.0                   |
| 10                    | 0.1                   |
| 12                    | 0.3                   |
| 14                    | 1.0                   |
| 16                    | 0.1                   |
| 18                    | 0.0                   |
| 20                    | 0.0                   |
</details>

e   
![](images/820f44edcb9d189b70ca605f4d6305aceb4c9f1ef79554ce8839e4e45663789f.jpg)

<details>
<summary>line</summary>

| Retention volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 6                     | 0.0                   |
| 8                     | 0.0                   |
| 10                    | 0.0                   |
| 12                    | 0.0                   |
| 14                    | 1.0                   |
| 16                    | 0.0                   |
| 18                    | 0.0                   |
| 20                    | 0.0                   |
</details>

f   
![](images/9dd9c25d58d93099363164f6599927ac5bafa8199308ee195e553b0ec146531b.jpg)

<details>
<summary>line</summary>

| Retention volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 6                     | 0.0                   |
| 8                     | 0.0                   |
| 10                    | 0.0                   |
| 12                    | 0.0                   |
| 14                    | 1.0                   |
| 16                    | 0.0                   |
| 18                    | 0.0                   |
| 20                    | 0.0                   |
</details>

g   
![](images/221c57af7a4bb3a50c40af59dba0a135d8dfa208d6e25396489690cfd3d65fc4.jpg)

<details>
<summary>line</summary>

| Counts vs. Deconvoluted Mass (amu) | Value     |
| -------------------------------- | --------- |
| Expected Ave. Mass.             | 14025.5   |
| Observed Ave. Mass.              | 14025.9   |
</details>

h

![](images/f96cd83dc4feca043c32850bb5684229bb39e4c4df7962ca38cba9c2dc93cac3.jpg)

<details>
<summary>scatter</summary>

| Counts vs. Deconvoluted Mass (amu) | 13879.76 |
| :--- | :--- |
| 13879.3 | Observed Ave. Mass = 13879.8 |
| 14000 | 10000 |
| 15000 | 12000 |
| 16000 | 14000 |
| 17000 | 16000 |
| 18000 | 18000 |
| 19000 | 20000 |
| 20000 | 22000 |
| 21000 | 24000 |
| 22000 | 26000 |
| 23000 | 28000 |
| 24000 | 30000 |
| 25000 | 32000 |
| 26000 | 34000 |
| 27000 | 36000 |
| 28000 | 38000 |
| 29000 | 40000 |
| 30000 | 42000 |
| 31000 | 44000 |
| 32000 | 46000 |
| 33000 | 48000 |
| 34000 | 50000 |
| 35000 | 52000 |
| 36000 | 54000 |
| 37000 | 56000 |
| 38000 | 58000 |
| 39000 | 60000 |
| 40000 | 62000 |
| 41000 | 64000 |
| 42000 | 66000 |
| 43000 | 68000 |
| 44000 | 70000 |
| 45000 | 72000 |
| 46000 | 74000 |
| 47000 | 76000 |
| 48000 | 78000 |
| 49000 | 80000 |
| 50000 | 82000 |
| 51000 | 84000 |
| 52000 | 86000 |
| 53000 | 88000 |
| 54000 | 9000
 |
| 55111 | 92111 |
| 56111 | 94111 |
| 57111 | 96111 |
| 58111 | 98111 |
| 59111 | 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1 ,
</details>

i

![](images/fba1b33572286abfd56091038d4432b43877b40d471f4dc40fcb2365c6604d42.jpg)

<details>
<summary>line</summary>

| Counts vs. Deconvoluted Mass (amu) | Value     |
| --------------------------------- | --------- |
| 12992.77                           | 13966.76  |
| 13966.5                            | 13966.5   |
| Observed Ave. Mass.                 | 13966.8   |
</details>

j   
![](images/b901faa022656c6f6858e9edabc21fc8ab765664458d6e0e447fd050c02b3fc9.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | 25     | 95     | Cooled |
| --------------- | ------ | ------ | ------- |
| 200             | 25     | 10     | 15      |
| 220             | -10    | -10    | -10     |
| 240             | 0      | 0      | 0       |
| 260             | 0      | 0      | 0       |
</details>

![](images/f67b017e9b8ab5b0ef4ae9c7fec742077f81976a63bc70dbd6dd215b626d5d4a.jpg)

<details>
<summary>line</summary>

| Temperature (C°) | MRE (×1000 MRE) |
| ---------------- | --------------- |
| 20               | -14.5           |
| 30               | -14.0           |
| 40               | -13.5           |
| 50               | -13.0           |
| 60               | -12.5           |
| 70               | -12.0           |
| 80               | -11.5           |
| 90               | -11.0           |
| 100              | -10.5           |
</details>

k   
![](images/8e1f453544dd8c41334537c9243571da02300258eb2eacb955289bbfa3a7561b.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | 25     | 95     | Cooled |
| --------------- | ------ | ------ | ------- |
| 200             | 20     | 15     | 18      |
| 220             | -10    | -8     | -12     |
| 240             | -2     | -3     | -5      |
| 260             | 0      | 0      | 0       |
</details>

![](images/39a39b44b468aad2081f1189cfe551cceff1d7c66c31099b163541b4237a7a66.jpg)

<details>
<summary>line</summary>

| Temperature (C°) | ×1000 MRE |
| ---------------- | --------- |
| 20               | -14       |
| 40               | -13       |
| 60               | -12       |
| 80               | -10       |
| 100              | -8        |
</details>

|   
![](images/e81a71a1016d6d508334cfe457e8a2c643b91585c704e198f684133a1bd1af8f.jpg)

<details>
<summary>line</summary>

| Retention volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 12                    | 0.9                   |
</details>

![](images/5ac87ece9cbb1a655a6cbe9ce1b8c994c63a2c0e0dcf2de708841a629fda0b9b.jpg)

<details>
<summary>text_image</summary>

250
150
100
75
50
37
25
20
15
10
kDa
</details>

![](images/04c64d19eabfcd7ed01131a60ebdee72f68453adb44f23b137c77c102db65e05.jpg)

<details>
<summary>line</summary>

| Well No. | Luminescence Intensity |
| -------- | ---------------------- |
| B6       | 0.0                    |
| B7       | 1.0e5                  |
| B8       | 3.0e5                  |
| B9       | 1.1e5                  |
| B10      | 1.45e5                 |
| B11      | 7.5e5                  |
| B12      | 7.5e5                  |
| C1       | 1.5e5                  |
| C2       | 1.35e5                 |
| C3       | 5.0e5                  |
| C4       | 1.0e5                  |
| C5       | 0.0                    |
</details>

Extended Data Fig. 3| Expression, purification and structural characterization of LuxSit variants. a–c, The recombinant expression of a, LuxSit, b, LuxSit-i, and c, LuxSit-f in E. coli. Annotations for each lane are the following – 1: Pre-IPTG; 2: Post-IPTG; 3: Soluble lysate; 4: Flow-through; 5: Wash; 6: Elusion; 7: Post-TEV cleavage; 8: Post-SEC. d–f, Size-exclusion chromatography of the purified d, LuxSit; e, LuxSit-i; and f, LuxSit-f monomer. g–i, Deconvoluted mass spectrum of g, LuxSit, h, LuxSit-i, and i, LuxSit-f, j, k, Far-ultraviolet circular   
dichroism (CD) spectra (Left panel) of j, LuxSit-i; and k, LuxSit-f at 25 °C (black line), 95 °C (red line) and cooled back to 25 °C (green line). CD melting curve at 220 nm (Right panel). l, Dimeric SEC peak was observed when LuxSit-i was concentrated to a high concentration (-50 μM) in Tris pH 8.0 buffer. Both dimeric and monomeric SEC fractions showed the expected size on SDS-PAGE and both peaks were catalytically active to emit luminescence in the presence of 25 μM DTZ.

a   
![](images/aaa98e8ce72f6064036fea53980b463bbdc5161c0670482a2f0ebee798bd50a4.jpg)

<details>
<summary>text_image</summary>

250
150
100
75
50
37
25
20
15
10
5
kDa
HTZ3-D2
HTZ3-G4
</details>

b

![](images/54095a4f2a2b4289103c7f79c1752a654d863d912eea43725215651eb66fe7d3.jpg)

<details>
<summary>chemical</summary>

3D molecular structure of HTZ3-D2, showing green and blue active site residues with red oxygen atoms
</details>

![](images/1c38d5aab7caee401046c2e02a8dfe6b9420a5e71393525c1bd2baccce0c8c45.jpg)

<details>
<summary>chemical</summary>

3D molecular structure of HTZ3-G4, showing protein-ligand binding with secondary structure elements
</details>

C   
![](images/49b8a2d8adbc1bda403c22588e8b62085532dfc4b1c625f7291c5b6a2505db89.jpg)

<details>
<summary>line</summary>

| Retention Volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 8                     | 0.0                   |
| 10                    | 0.0                   |
| 12                    | 0.0                   |
| 14                    | 0.0                   |
| 16                    | 1.0                   |
| 18                    | 0.0                   |
| 20                    | 0.0                   |
</details>

![](images/3734b5aa718eaeaacdaeb7b8d4e6f6b070ca5cb026dc6fc5e7325e7d7ea316f0.jpg)

<details>
<summary>line</summary>

| Counts vs. Deconvoluted Mass (amu) | Value     |
| --------------------------------- | --------- |
| 14036.18                          | 14166.8   |
| 14036.2                           | -Met      |
</details>

![](images/1f28e871443fb3f83ddf133ebd2c7b87507e388b8ebe54445d5b016e6f5b04f6.jpg)

<details>
<summary>bar</summary>

| Group    | Normalized Luminescence % |
| -------- | ------------------------- |
| CTZ      | ~2                        |
| bis-CTZ  | ~2                        |
| f-CTZ    | ~45                       |
| e-CTZ    | ~40                       |
| PP-CTZ   | ~10                       |
| v-CTZ    | ~15                       |
| FRZ      | ~3                        |
| h-CTZ    | ~95                       |
| 8pyDTZ   | ~5                        |
| DTZ      | ~5                        |
</details>

d   
![](images/92326510af3bf10ba154a1993d127478b7ccddb787984dc00f6348ae74969bb9.jpg)

<details>
<summary>line</summary>

| Retention Volume (mL) | Normalized Absorbance |
| --------------------- | --------------------- |
| 8                     | 0.0                   |
| 10                    | 0.0                   |
| 12                    | 0.0                   |
| 14                    | 1.0                   |
| 16                    | 0.0                   |
| 18                    | 0.0                   |
| 20                    | 0.0                   |
</details>

![](images/201f5fe01e9c4cda3e616390aff256c64607dd1a72f575e624fb64e1d67df0b2.jpg)

<details>
<summary>line</summary>

| Counts vs. Deconvoluted Mass (amu) | Value     |
| --------------------------------- | --------- |
| 14176.24                          | 14306.8   |
| 14176.2                            | (-Met)    |
</details>

![](images/db85db5c057bc3d717fe17d5922b3c1dc12f025a2c040e6d84d107a29d916085.jpg)

<details>
<summary>bar</summary>

| Category   | Normalized Luminescence % |
| ---------- | ------------------------- |
| CTZ        | ~5                        |
| bis-CTZ    | ~1                        |
| f-CTZ      | ~18                       |
| e-CTZ      | ~10                       |
| PP-CTZ     | ~5                        |
| v-CTZ      | ~3                        |
| FRZ        | ~1                        |
| h-CTZ      | ~95                       |
| 8pyDTZ     | ~1                        |
| DTZ        | ~2                        |
</details>

e   
![](images/a9dd6ca852b84f93f7a4ac630cd54a8dd7f745291ba4c8e73d92bcfab758bfa3.jpg)

<details>
<summary>line</summary>

| Concentration (µM) | LuxSit/DTZ | HTZ3-D2/h-CTZ | HTZ3-G4/h-CTZ |
| ------------------ | ---------- | ------------- | ------------- |
| 0                  | 0          | 0             | 0             |
| 5                  | 12000      | 3000          | 4000          |
| 10                 | 16000      | 5000          | 8000          |
| 25                 | 24000      | 7000          | 12000         |
| 50                 | 29000      | 8000          | 15000         |
</details>

Extended Data Fig. 4 | Expression, purification and activity measurement of selected de-novo-designed luciferases for h-CTZ. a, Coomassie-stained SDS-PAGE of HTZ3-D2 and HTZ3-G4 purified from recombinant expression in E. coli. b, Magnified views of HTZ3-D2 (left panel) and HTZ3-G4 (right panel) illustrated the side-chain preorganization of luciferase-h-CTZ interactions. c,d, Size-exclusion chromatography (left), deconvoluted mass spectrum (middle), and the normalized luciferase activities on selected compounds   
(right) of c, HTZ3-D2 and d, HTZ3-G4, which suggested high specificity for the design target substrate, h-CTZ. e, Substrate concentration dependence of LuxSit (w/ DTZ), HTZ3-D2 (w/ h-CTZ), and HTZ3-G4 (w/ h-CTZ) activity in PBS. All data points were fitted to the Michaelis-Menten equation. HTZ3-D2 and HTZ3-G4 showed $K_{m}$ values of 7.9 and 19.5 $\mu$ M with \~25% and \~58% $I_{max}$ of LuxSit, respectively. Data are presented as mean ± s.d. (n = 3).

a   
![](images/70490837996707923797a382cb6672ba5d28c11b639dfeb8e405ab17f4717917.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG_mutation |
| --------------------- | -------------------------- |
| 10^2                  | -0.4                       |
| 10^2                  | -0.2                       |
| 10^2                  | 0.0                        |
| 10^2                  | 0.2                        |
| 10^2                  | 0.4                        |
| 10^3                  | -0.2                       |
| 10^3                  | 0.0                        |
| 10^3                  | 0.2                        |
| 10^3                  | 0.4                        |
| 10^4                  | -0.2                       |
| 10^4                  | 0.0                        |
| 10^5                  | -0.2                       |
| 10^5                  | 0.2                        |
| 10^5                  | 0.4                        |
</details>

![](images/2d862e2de9170470718a014ed337e1d4ec0ed125d286fd828a1d5dde500f63cf.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG_mutation |
| --------------------- | -------------------------- |
| 10^2                  | 9                          |
| 10^2                  | 5                          |
| 10^2                  | 4                          |
| 10^2                  | 3                          |
| 10^2                  | 2                          |
| 10^2                  | 1                          |
| 10^2                  | 0.5                        |
| 10^2                  | 0.2                        |
| 10^2                  | 0.1                        |
| 10^2                  | 0.05                       |
| 10^2                  | 0.02                       |
| 10^2                  | 0.01                       |
| 10^2                  | 0.005                      |
| 10^2                  | 0.002                      |
| 10^2                  | 0.001                      |
| 10^2                  | 0.0005                     |
| 10^2                  | 0.0002                     |
| 10^2                  | 0.0001                     |
| 10^2                  | 0.00005                    |
| 10^2                  | 0.00002                    |
| 10^2                  | 0.00001                    |
| 10^2                  | 0.000005                   |
| 10^2                  | 0.000002                   |
| 10^2                  | 0.000001                   |
| 10^2                  | 0.0000005                  |
| 10^2                  | 0.0000002                  |
| 10^2                  | 0.0000001                  |
| 10^2                  | 0.00000005                 |
| 10^2                  | 0.00000002                 |
| 10^2                  | 0.00000001                 |
| 10^2                  | 0.000000005                |
| 10^2                  | 0.000000002                |
| 10^2                  | 0.000000001                |
| 10^2                  | 0.0000000005               |
| 10^2                  | 0.0000000002               |
| 10^2                  | 0.0000000001               |
| 10^2                  | 0.00000000005              |
| 10^2                  | 0.00000000002              |
| 10^2                  | 0.00000000001              |
| 10^2                  | 0.000000000005             |
| 10^2                  | 0.000000000002             |
| 10^2                  | 0.000000000001             |
| 10^2                  | 6                          |
| 16^2                  | 6                          |
| 16^2                  | 4                          |
| 16^2                  | 3                          |
| 16^2                  | 2                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| 16^2                  | 1                          |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>                | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>8</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
| <sup>}8</sup>        | <sup>4</sup>                |
</details>

b   
![](images/d1cdc8e0987e213ccda7fc650a55dc4121efcbb908db94a8465258c780e32ee9.jpg)

<details>
<summary>scatter</summary>

| Point | Experimental activity | Computational ddG mutation |
|-------|------------------------|----------------------------|
| P     | ~10^3                  | -0.5                       |
| V     | ~10^3                  | -0.25                      |
| Y     | ~10^3                  | -0.25                      |
| K     | ~10^3                  | -0.25                      |
| C     | ~10^3                  | -0.25                      |
| M     | ~10^4                  | 1.25                       |
| F     | ~10^4                  | 0.5                        |
| W     | ~10^4                  | 0.25                       |
| A     | ~10^4                  | -0.25                      |
| E     | ~10^4                  | -0.25                      |
| D     | ~10^5                  | 0.0                        |
</details>

![](images/b6cc31e5d2b5df6f933f7c0a6599a12334181e379ef49db8b0a07787d7436742.jpg)

<details>
<summary>scatter</summary>

| Label | Experimental activity | Computational ddG mutation |
|-------|------------------------|-----------------------------|
| R     | ~10^5                  | ~3                          |
| W     | ~10^3                  | ~1                          |
| D     | ~10^3                  | ~-1                         |
| K     | ~10^3                  | ~-1                         |
| P     | ~10^3                  | ~-1                         |
| E     | ~10^2                  | ~0                          |
| C     | ~10^2                  | ~-1                         |
| L     | ~10^2                  | ~-2                         |
| Y     | ~10^2                  | ~-3                         |
| M     | ~10^2                  | ~-3                         |
| F     | ~10^2                  | ~-4                         |
</details>

C   
![](images/458a10ef171eb8c99f46175cbfce5e2ac27570d9023c716628d6a322477a5577.jpg)

<details>
<summary>chemical</summary>

Molecular structure of a wildtype protein with labeled residues and ddG_bind rank color scale
</details>

d   
![](images/153b4e24eeaef41df298b85cd8bd821aa14b970bd113ec7315273ab5a07c1d2b.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | -------------------------- |
| 10^2                  | 3                          |
| 10^2                  | 5                          |
| 10^2                  | 4                          |
| 10^2                  | 5                          |
| 10^2                  | 4                          |
| 10^2                  | 5                          |
| 10^2                  | 6                          |
| 10^3                  | 5                          |
| 10^3                  | 6                          |
| 10^3                  | 5                          |
| 10^3                  | 4                          |
| 10^3                  | 5                          |
| 10^3                  | 6                          |
| 10^3                  | 5                          |
| 10^3                  | 4                          |
| 10^3                  | 5                          |
| 10^3                  | 6                          |
| 10^3                  | 5                          |
| 10^3                  | 4                          |
| W                     | 0                          |
</details>

![](images/7bf3558b99d68c9fc9f8326450f41a3b877ee723fd547e8bea1df27ddc7f9238.jpg)

<details>
<summary>scatter</summary>

| Gene | Computational ddG_mutation |
|------|-----------------------------|
| P    | 6                           |
| R    | 7                           |
| K    | 6                           |
| G    | 5                           |
| W    | 6                           |
| A    | 5                           |
| M    | 4                           |
| Q    | 3                           |
| H    | 2                           |
| Y    | 1                           |
| F    | 0                           |
</details>

![](images/d84b9221a6fe1ab711c6e3964f167c22406fba99504a90bad2747cdb41b68826.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | --------------------------- |
| 10^3                  | 4                           |
| 10^3                  | 3                           |
| 10^3                  | 2                           |
| 10^3                  | 2                           |
| 10^3                  | 1                           |
| 10^5                  | 13                          |
</details>

![](images/624a888cd51e37321cb0c1a546988d6f667728c606132f37d10c65ccd9e9aefb.jpg)

<details>
<summary>scatter</summary>

| Label | Experimental activity | Computational ddG_mutation |
|-------|------------------------|-----------------------------|
| K     | ~10^2                  | ~4.5                        |
| N     | ~10^2                  | ~2.2                        |
| G     | ~10^2                  | ~2.0                        |
| C     | ~10^2                  | ~2.0                        |
| J     | ~10^2                  | ~1.8                        |
| T     | ~10^3                  | ~2.0                        |
| Y     | ~10^3                  | ~2.0                        |
| M     | ~10^3                  | ~1.0                        |
| W     | ~10^3                  | ~3.5                        |
| Y     | ~10^4                  | ~1.0                        |
| F     | ~10^5                  | ~0.0                        |
</details>

e   
![](images/4b6ea5c42116a3b7b08fd87145e5f530d6f4e4664267974c776394862279c9ad.jpg)

<details>
<summary>scatter</summary>

| Gene | Experimental activity | Computational ddG mutation |
|------|------------------------|-----------------------------|
| D    | ~10^3                  | 6                           |
| M    | ~10^3                  | 4                           |
| Y    | ~10^4                  | 6                           |
| L    | ~10^4                  | 4                           |
| R    | ~10^4                  | 7                           |
| J    | ~10^4                  | 6                           |
| H    | ~10^4                  | 6                           |
| G    | ~10^4                  | 6                           |
| N    | ~10^4                  | 6                           |
| E    | ~10^4                  | 6                           |
| H    | ~10^4                  | 5                           |
| W    | ~10^3                  | 0                           |
</details>

![](images/0207f814d4d833a70f8ca1e315f19cae784851f611c7accc43974eb634a1ca09.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | -------------------------- |
| P                     | 2.0                        |
| L                     | 1.0                        |
| A                     | 2.0                        |
| D                     | 3.0                        |
| M                     | 0.5                        |
| W                     | -2.0                       |
| R                     | 0.0                        |
| C                     | 2.0                        |
</details>

![](images/fadfb5a7d6d1d975f74748c0ccdfcca05eefd77fed818f47cfd99759b35de902.jpg)

<details>
<summary>scatter</summary>

W100X
| Experimental activity | Computational ddG mutation |
|---|---|
| 10^4 | 0.195 |
| 10^3 | 0.185 |
| 10^3 | 0.150 |
| 10^4 | 0.175 |
| 10^4 | 0.125 |
| 10^4 | 0.075 |
| 10^4 | 0.025 |
| 10^4 | 0.015 |
| 10^4 | 0.010 |
| 10^4 | 0.005 |
| 10^4 | 0.002 |
| 10^4 | 0.001 |
E
P
T
N
H
V
L
M
F
</details>

f   
![](images/7808313445228e46772063f1bf1c297d2871d3d1a78a74abeccd715a2aa37922.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG_mutation |
| --------------------- | -------------------------- |
| 10^2                  | 4                          |
| 10^3                  | 8                          |
| 10^4                  | 6                          |
| 10^5                  | 5                          |
| 10^6                  | 1                          |
</details>

![](images/8933d1f8d3f0a26b3548d7ae627618152d0777357386c044b5ca13395f9eefb9.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | -------------------------- |
| 10^2                  | 2.5                        |
| 10^2                  | 1.5                        |
| 10^2                  | 1.0                        |
| 10^2                  | 0.8                        |
| 10^2                  | 0.5                        |
| 10^4                  | 3.0                        |
| 10^4                  | 1.0                        |
| 10^4                  | 0.5                        |
| 10^5                  | 0.1                        |
</details>

![](images/3eaf49bf5b62c8194aec4e760a84067e1245c23fb7b424258b7bc11ab875ce23.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG_mutation |
| --------------------- | -------------------------- |
| 10^1                  | 6                          |
| 10^2                  | 5                          |
| 10^2                  | 4                          |
| 10^2                  | 3                          |
| 10^2                  | 2                          |
| 10^2                  | 1                          |
| 10^3                  | 8                          |
| 10^3                  | 9                          |
| 10^3                  | 10                         |
| 10^3                  | 11                         |
| 10^4                  | 6                          |
| 10^4                  | 5                          |
| 10^4                  | 4                          |
| 10^4                  | 3                          |
| 10^4                  | 2                          |
| 10^4                  | 1                          |
| 10^5                  | 6                          |
| 10^5                  | 5                          |
| 10^5                  | 4                          |
| 10^5                  | 3                          |
| 10^5                  | 2                          |
| 10^5                  | 1                          |
</details>

![](images/2bf9dd532953b0e7a48bd1f7969fea0925edffabc12e0ce6afc5b5fc2143c955.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | -------------------------- |
| 10^4                  | 1.5                        |
| 10^5                  | 2.0                        |
| 10^5                  | 3.5                        |
| 10^5                  | 1.0                        |
| 10^5                  | 0.5                        |
| 10^5                  | 0.0                        |
| 10^6                  | 1.5                        |
| 10^6                  | 1.0                        |
| 10^6                  | 0.5                        |
| 10^6                  | 0.0                        |
</details>

![](images/2560d5c4ef958ab80cbf44e250c10084201de31028b5f22fe912af93288a9c20.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | --------------------------- |
| 10^4                  | 1                           |
| 10^4                  | 2                           |
| 10^4                  | 3                           |
| 10^4                  | 4                           |
| 10^4                  | 5                           |
| 10^4                  | 6                           |
| 10^4                  | 7                           |
| 10^4                  | 8                           |
| 10^4                  | 9                           |
| 10^4                  | 10                          |
| 10^4                  | 11                          |
| 10^4                  | 12                          |
| 10^5                  | 1                           |
| 10^5                  | 2                           |
| 10^5                  | 3                           |
| 10^5                  | 4                           |
| 10^5                  | 5                           |
| 10^5                  | 6                           |
| 10^5                  | 7                           |
| 10^5                  | 8                           |
| 10^5                  | 9                           |
| 10^5                  | 10                          |
| 10^5                  | 11                          |
| 10^5                  | 12                          |
</details>

![](images/68b919a304eaf8e9dcbb5998f6ad9f711995b51bd2872355b309b61bf0a83422.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG mutation |
| --------------------- | --------------------------- |
| 10^0                  | 4                           |
| 10^0                  | 5                           |
| 10^0                  | 6                           |
| 10^0                  | 7                           |
| 10^0                  | 8                           |
| 10^0                  | 9                           |
| 10^0                  | 10                          |
| 10^0                  | 11                          |
| 10^0                  | 12                          |
| 10^0                  | 13                          |
| 10^0                  | 14                          |
| 10^0                  | 15                          |
| 10^0                  | 16                          |
| 10^0                  | 17                          |
| 10^0                  | 18                          |
| 10^0                  | 19                          |
| 10^0                  | 20                          |
| 10^0                  | 21                          |
| 10^0                  | 22                          |
| 10^0                  | 23                          |
| 10^0                  | 24                          |
| 10^0                  | 25                          |
| 10^0                  | 26                          |
| 10^0                  | 27                          |
| 10^0                  | 28                          |
| 10^0                  | 29                          |
| 10^0                  | 30                          |
| 10^0                  | 31                          |
| 10^0                  | 32                          |
| 10^0                  | 33                          |
| 10^0                  | 34                          |
| 10^0                  | 35                          |
| 10^0                  | 36                          |
| 10^0                  | 37                          |
| 10^0                  | 38                          |
| 10^0                  | 39                          |
| 10^0                  | 40                          |
| 10^0                  | 41                          |
| 10^0                  | 42                          |
| 10^0                  | 43                          |
| 10^0                  | 44                          |
| 10^0                  | 45                          |
| 10^0                  | 46                          |
| 10^0                  | 47                          |
| 10^0                  | 48                          |
| 10^0                  | 49                          |
| 10^0                  | 50                          |
| 10^0                  | 51                          |
| 10^0                  | 52                          |
| 10^0                  | 53                          |
| 10^0                  | 54                          |
| 10^0                  | 55                          |
| 10^0                  | 56                          |
| 10^0                  | 57                          |
| 10^0                  | 58                          |
| 10^0                  | 59                          |
| 10^0                  | 60                          |
| 10^0                  | 61                          |
| 10^0                  | 62                          |
| 10^0                  | 63                          |
| 10^0                  | 64                          |
| 10^0                  | 65                          |
| 10^0                  | 66                          |
| 10^0                  | 67                          |
| 10^0                  | 68                          |
| 10^0                  | 69                          |
| 10^0                  | 70                          |
| 10^0                  | 71                          |
| 10^0                  | 72                          |
| 10^0                  | 73                          |
| 10^0                  | 74                          |
| 10^0                  | 75                          |
| 10^0                  | 76                          |
| 10^0                  | 77                          |
| 10^0                  | 78                          |
| 10^0                  | 79                          |
| 10^0                  | 80                          |
| 10^0                  | 81                          |
| 10^0                  | 82                          |
| 10^0                  | 83                          |
| 10^0                  | 84                          |
| 10^0                  | 85                          |
| 10^0                  | 86                          |
| 10^0                  | 87                          |
| 10^0                  | 88                          |
| 10^0                  | 89                          |
| 10^0                  | 90                          |
| 10^0                  | 91                          |
| 10^0                  | 92                          |
| 10^0                  | 93                          |
| 10^0                  | 94                          |
| 10^0                  | 95                          |
| 10^0                  | 96                          |
| 10^0                  | 97                          |
| 10^0                  | 98                          |
| 10^0                  | 99                          |
| 10^0                  | 100                         |
| ~5×                   | ~5×                       |
| ~5×                   | ~6×                       |
| ~5×                   | ~7×                       |
| ~5×                   | ~8×                       |
| ~5×                   | ~9×                       |
| ~5×                   | ~1×                       |
| ~5×                   | ~2×                       |
| ~5×                   | ~3×                       |
| ~5×                   | ~4×                       |
| ~5×                   | ~5×                       |
| ~5×                   | ~6×                       |
| ~5×                   | ~7×                       |
| ~5×                   | ~8×                       |
| ~5×                   | ~9×                       |
| ~5×                   | ~1×                       |
| ~5×                   | ~2×                       |
| ~5×                   | ~3×                       |
| ~5×                   | ~4×                       |
</details>

![](images/9fb0c02a8357a4994140631bee3e6565b4f580b0e55d33fdd01e2a02063177ae.jpg)

<details>
<summary>scatter</summary>

| Gene | Experimental activity | Computational ddG mutation |
|------|------------------------|-----------------------------|
| P    | ~10^2                  | ~1.00                       |
| G    | ~10^2                  | ~1.60                       |
| D    | ~10^2                  | ~1.10                       |
| F    | ~10^2                  | ~0.90                       |
| S    | ~10^2                  | ~1.30                       |
| H    | ~10^2                  | ~0.85                       |
| K    | ~10^2                  | ~0.90                       |
| N    | ~10^2                  | ~1.00                       |
| T    | ~10^2                  | ~0.75                       |
| Q    | ~10^2                  | ~0.50                       |
| L    | ~10^2                  | ~0.25                       |
| M    | ~10^2                  | ~0.10                       |
| Y    | ~10^2                  | ~0.05                       |
</details>

![](images/dc9f0d748962e8208cb903c6e510149ae1fb72942ddf36305a65aa862592294c.jpg)

<details>
<summary>scatter</summary>

| Label | Experimental activity | Computational ddG mutation |
|-------|------------------------|------------------------------|
| W     | ~10^4                  | 20.0                         |
| K     | ~10^4                  | 17.5                         |
| Y     | ~10^4                  | 19.0                         |
| R     | ~10^4                  | 16.0                         |
| H     | ~10^4                  | 12.0                         |
| Q     | ~10^4                  | 11.0                         |
| T     | ~10^4                  | 7.0                          |
| S     | ~10^4                  | 2.0                          |
| Y     | ~10^4                  | 6.0                          |
| J     | ~10^4                  | 9.0                          |
| C     | ~10^4                  | 0.5                          |
| M     | ~10^4                  | 6.0                          |
</details>

![](images/b5e5b689e092371fbbc604ed90d457063ff0cc114234ee060a8ca09c5efe6cb5.jpg)

<details>
<summary>scatter</summary>

| Experimental activity | Computational ddG_mutation |
| --------------------- | -------------------------- |
| 10^3                  | 6                          |
| 10^4                  | 2                          |
| 10^5                  | 1                          |
| 10^6                  | 2                          |
</details>

![](images/3730d17a735efeb5e6fe1a6756cf183c1599aac0d98e6a93085f9a4835fc0eb9.jpg)

<details>
<summary>scatter</summary>

| Gene | Experimental activity | Computational ddG mutation |
|------|------------------------|-----------------------------|
| R    | ~10^4                  | ~24                         |
| K    | ~10^4                  | ~15                         |
| E    | ~10^4                  | ~10                         |
| F    | ~10^4                  | ~8                          |
| L    | ~10^4                  | ~7                          |
| W    | ~10^4                  | ~6                          |
| S    | ~10^4                  | ~3                          |
| A_C  | ~10^4                  | ~2                          |
| Y    | ~10^5                  | ~1                          |
</details>

Extended Data Fig. 5 | Predicted changes in substrate-binding free energy from binding-site mutations. The calculated dd $G_{bind}$ of each mutation was plotted as a function of the relative average experimental luciferase activity. The dd $G_{bind}$ of hypothetical catalytic residues: a, Tyr14–His98 and b, Asp18–Arg65 dyads were generally not the lowest, which suggested that these designed catalytic residues are not favourable for substrate binding. Red dots   
represent the wild-type (LuxSit) amino acids. The rank of wild-type dd $G_{bind}$ for each position screened for activity is shown with a heat map in c. d–f, The wild-type dd $G_{bind}$ of the residues designed for d, e, π–π stacking or f, hydrophobic interactions were the lowest compared to the mutation dd $G_{bind}$ values. This shows that the sequence is near-optimal for substrate binding and the design model is reliable.

a   
![](images/da6a894d5a02350a73c4802d3f3d76ed5e210082bbd08f248eea07ef79672c9e.jpg)

<details>
<summary>bar</summary>

| Sample ID       | Luminescence Activity |
| --------------- | --------------------- |
| 60A/96L/110V    | 5.5e6                 |
| 60S/96L/110V    | 2.8e6                 |
| 60T/96L/110I    | 3.7e6                 |
| 60G/96L/110V    | 3.2e6                 |
| 60R/96L/110V    | 1.8e6                 |
| 60V/96L/110V    | 1.9e6                 |
| 60D/96L/110V    | 2.0e6                 |
| 60N/96L/110I    | 1.5e6                 |
| 60T/96L/110V    | 1.4e6                 |
| 60H/96L/110V    | 1.4e6                 |
| 60S/96L/110I    | 1.2e6                 |
| 60Y/96L/110V    | 1.1e6                 |
| 60D/96L/110I    | 1.3e6                 |
| 60R/96L/110I    | 0.6e6                 |
| 60C/96L/110I    | 1.2e6                 |
| 60C/96L/110V    | 1.0e6                 |
| 60A/96L/110I    | 0.7e6                 |
| 60R/96L/110V    | 1.1e6                 |
| 60V/96L/110A    | 1.0e6                 |
| 60S/96M/110V    | 0.9e6                 |
| 60K/96L/110V    | 0.5e6                 |
| 60A/96M/110V    | 0.8e6                 |
| 60N/96C/110V    | 0.7e6                 |
| 60Q/96L/110V    | 0.7e6                 |
| 60T/96I/110V    | 0.4e6                 |
| 55S/60H/96L/110I | 0.5e6                |
| 60W/96L/110A    | 0.5e6                 |
| 60S/96I/110V    | 0.2e6                 |
| 60R/96M/110V    | 0.4e6                 |
| 60D/96M/110I    | 0.4e6                 |
| 60T/96M/110V    | 0.3e6                 |
| 60P/96L/110V    | 0.3e6                 |
| 60*96L/110V     | 0.3e6                 |
| 60D/96M/110V    | 0.3e6                 |
| 60K/96M/110V    | 0.2e6                 |
| 60V/96M/110V    | 0.2e6                 |
| 60S/96L/110A    | 0.2e6                 |
| 60V/96I/110V    | 0.2e6                 |
| 60C/96L/110A    | 0.2e6                 |
| 60C/96M/110C    | 0.2e6                 |
| 60N/96V/110V    | 0.2e6                 |
| 60H/96L/110C    | 0.2e6                 |
| 60S/96L/110L    | 0.2e6                 |
| 60W/96L/110C    | 0.2e6                 |
| Parent          | 0.2e6                 |
| 60V/96L/110C    | 0.2e6                 |
| 60D/73H/96A/110V | 0.2e6               |
| 60W/96V/110I    | 0.2e6                 |
| 60R/96M/110C    | 0.2e6                 |
| 60G/96L/110C    | 0.2e6                 |
| 60C/96V/110P    | 0.2e6                 |
| 60T/96L/110L    | 0.2e6                 |
| 60P/96R/110V    | 0.2e6                 |
| 60S/96L/110C    | 0.2e6                 |
| 38L/60R/96G/110T | 0.2e6               |
| 45L/38L/95G      | 0.2e6                 |
| 45T/38L        | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
| A/C           | 0.2e6                 |
</details>

b   
![](images/2307fb3af816c4e59aa6b2145ce2155f1d33c87480643ed82745fb531b7b1878.jpg)

<details>
<summary>bar</summary>

| Position | Luminescence Activity |
| -------- | --------------------- |
| A        | ~3.5e6                |
| S        | ~1.5e6                |
| T        | ~1.2e6                |
| G        | ~1.8e6                |
| R        | ~0.8e6                |
| V        | ~0.9e6                |
| D        | ~1.0e6                |
| N        | ~1.7e6                |
| H        | ~1.9e6                |
| Y        | ~1.4e6                |
| C        | ~0.7e6                |
| K        | ~0.6e6                |
| Q        | ~0.8e6                |
| W        | ~0.5e6                |
| P        | ~0.4e6                |
| L        | ~0.3e6                |
</details>

C   
![](images/6439316d832660d1be3fdd0c1b89b94f19235aee73f7d12f4dbbfbd464e45fb4.jpg)

<details>
<summary>bar</summary>

| Category | Luminescence Activity |
| -------- | --------------------- |
| L        | ~4.5e6                |
| I        | ~1.0e6                |
| M        | ~0.8e6                |
| C        | ~0.7e6                |
| H        | ~0.6e6                |
| V        | ~0.4e6                |
| R        | ~0.3e6                |
| T        | ~0.2e6                |
| S        | ~0.1e6                |
</details>

d

![](images/fedb19eace2f915ef82ebd691db1fd2e24d8b62feb8cda4a28416ee0aae871ff.jpg)

<details>
<summary>scatter</summary>

| Position | Luminescence Activity |
| -------- | --------------------- |
| V        | ~3.5e6                |
| I        | ~2.0e6                |
| A        | ~1.0e6                |
| L        | ~0.5e6                |
| C        | ~0.2e6                |
| P        | ~0.1e6                |
| G        | ~0.05e6               |
| S        | ~0.02e6               |
</details>

<table><tr><td></td><td>1</td><td>11</td><td>21</td><td>31</td><td>41</td><td>51</td></tr><tr><td>LuxSit</td><td>MSEEQIRQFL</td><td>RRFYEALDSG</td><td>DADTAASLFH</td><td>PGVTIHLWDG</td><td>VTFTSREEFR</td><td>EWFERLFSTR</td></tr><tr><td>LuxSit-i</td><td>MSEEQIRQFL</td><td>RRFYEALDSG</td><td>DADTAASLFH</td><td>PGVTIHLWDG</td><td>VTFTSREEFR</td><td>EWFERLFSTS</td></tr><tr><td>LuxSit-f</td><td>MSEEQIRQFL</td><td>RRFYEALDSG</td><td>DADTAASLFH</td><td>PGVTIHLWDG</td><td>VTFTSREEFR</td><td>EWFERLFSTR</td></tr><tr><td></td><td>61</td><td>71</td><td>81</td><td>91</td><td>101</td><td>111</td></tr><tr><td>LuxSit</td><td>KDAQREIKSL</td><td>EVRGDTVEVH</td><td>VQLHATHNGQ</td><td>KHTVDATHHW</td><td>HFRGNRVTEM</td><td>RVHINPTG</td></tr><tr><td>LuxSit-i</td><td>KDAQREIKSL</td><td>EVRGDTVEVH</td><td>VQLHATHNGQ</td><td>KHTVDLTHHW</td><td>HFRGNRVTEV</td><td>RVHINPTG</td></tr><tr><td>LuxSit-f</td><td>KDAQREIKSL</td><td>EVRGDTVEVH</td><td>VQLHATHNGQ</td><td>KHTVDMTHHW</td><td>HFRGNRVTEV</td><td>RVHINPTG</td></tr></table>

Extended Data Fig. 6 | Screening of a randomized NNK library at 60, 96 and 110 positions and sequence alignment between LuxSit and its variants. We generated a fully randomized library at 60, 96, and 110 positions to screen all possible combinations exhaustively. After the colony-based screening, we identified many colonies with strong luciferase activities with DTZ. Each colony was expressed individually in each well of 96-well plates (1 mL culture) and purified accordingly (see Supplementary Methods). a, Individual luminescence activity of each selected mutant was plotted and compared to the parent, LuxSit. Luminescence activities were measured in the presence of 25 $\mu$ M DTZ. Luminescence activity (RLU) was shown as the integrated signal over the first 15 min. Statistical analysis of the amino acid frequency versus the

luciferase activity at residue b, 60, c, 96, and d, 110. Data are presented as mean ± s.d. (n varies across each bar as the mutants were selected from a randomized library). Arg60 is confirmed to be mutable among all selected mutants as Arg60 may be structurally less well-defined because it emanates from a loop and has no hydrogen-bonding partner. Ala96 prefers larger side-chain substitutions (Leu, Ile, Met, and Cys), and Met110 favours hydrophobic residues (Val, Ile, and Ala). A newly discovered variant (R60S/A96L/M110V) with more than 100-fold higher photon flux over LuxSit was assigned LuxSit-i for its high brightness. In the sequence alignment, mutations are highlighted in yellow fonts and grey backgrounds. The conserved catalytic dyads of Asp18-Arg65 and Tyr14-His98 are in green and blue fonts.

a   
![](images/8a4ff5c30c84645a7224bb4f53156dd4cb48dab423f33828fe5382f1fc7ce006.jpg)

<details>
<summary>line</summary>

| Time (s) | LuxSit-i/HeLa | LuxSit-i/Purified | LuxSit-f/Purified |
| -------- | ------------- | ----------------- | ----------------- |
| 0        | 50            | 90                | 100               |
| 200      | 100           | 100               | 70                |
| 400      | 100           | 90                | 50                |
| 600      | 100           | 80                | 35                |
| 800      | 100           | 70                | 25                |
| 1000     | 100           | 60                | 20                |
| 1200     | 100           | 50                | 15                |
| 1400     | 100           | 40                | 10                |
| 1600     | 100           | 30                | 8                 |
| 1800     | 100           | 20                | 5                 |
| 2000     | 80            | 10                | 5                 |
</details>

b   
![](images/f5725087b8f49fec7638816bb42bb73d4052e77f9464a46d971feb4dc26b2c6b.jpg)

<details>
<summary>line</summary>

| Time (s) | pH6  | pH8  | pH10 |
| -------- | ---- | ---- | ---- |
| 0        | 120  | 120  | 120  |
| 250      | 90   | 70   | 50   |
| 500      | 70   | 40   | 10   |
| 750      | 50   | 20   | 0    |
| 1000     | 40   | 15   | 0    |
</details>

C

![](images/3b3b3d34a3851d4f752ba3aa35ddd404172c576561bfeae2b0a780d2aa46ecd3.jpg)

<details>
<summary>line</summary>

| Time (s) | LuxSit-i | LuxSit-f | RLuc |
| -------- | -------- | -------- | ---- |
| 0        | 0.0      | 0.0      | 0.0  |
| 200      | 6.0e4    | 5.0e4    | 1.8e5 |
| 500      | 2.0e4    | 1.5e4    | 5.0e3 |
| 1000     | 5.0e3    | 3.0e3    | 1.0e4 |
| 1500     | 1.0e3    | 5.0e2    | 2.0e3 |
| 2000     | 1.0e3    | 1.0e3    | 1.0e3 |
</details>

Extended Data Fig. 7 | Additional characterization of LuxSit variants.   
a, Normalized emission kinetics of 15,000 intact HeLa cells expressing LuxSit-i (red), 100 nM purified LuxSit-i (green), or 100 nM purified LuxSit-f (blue) in the presence of 50 $\mu$ M DTZ. The more extended emission kinetics in HeLa cells is likely due to the diffusion rate of DTZ across cell membranes. b, Normalized luminescence decay curves of LuxSit-i in various pH buffers revealed a   
pH-dependent catalytic mechanism. c, Luminescent quantum yield was estimated from the integrated luminescence signal until completely converting 125 pmol substrates to photons in the presence of 50 nM corresponding luciferase (see Supplementary Methods). Data are presented as mean (n = 3).

![](images/b64f392e46a91010f3a0327d9269da6c286632033c13f435ffb7556cc6d09690.jpg)

<details>
<summary>chemical</summary>

Reaction pathway diagram showing energy changes and transition states for a heterocyclic compound with labeled intermediates and transition energies in kcal/mol.
</details>

b   
![](images/22ef42ae0799c7849d38dbc4913d3348b7bdea97da7843038a244561d7778c39.jpg)

<details>
<summary>line</summary>

| Compound | Frequency (ns) | Distance (Å) - Blue Line | Distance (Å) - Red Line | Distance (Å) - Green Line | Distance (Å) - Blue Line | Distance (Å) - Red Line | Distance (Å) - Green Line | Distance (Å) - Blue Line |
|----------|----------------|--------------------------|-------------------------|---------------------------|--------------------------|-------------------------|---------------------------|--------------------------|
| H98      | 0.0            | ~3                       | ~7                      | ~7                        | ~3                       | ~7                      | ~7                        | ~3                       |
| d        | 0.0            | ~3                       | ~7                      | ~7                        | ~3                       | ~7                      | ~7                        | ~3                       |
| R65      | 0.0            | ~3                       | ~7                      | ~7                        | ~3                       | ~7                      | ~7                        | ~3                       |
</details>

C   
![](images/5c0abf1a4d5060cdc82627fccf9476a784f08ed6ecdcee9f887ff96a24930652.jpg)

<details>
<summary>chemical</summary>

Chemical structure of bis-CTZ peroxide anion in LuxSit-i, showing a fused ring system with phenyl and benzene substituents
</details>

![](images/76daa24819d4d981f8423b232aff35b01f5bb56f3f2361625c79c2faf25fb855.jpg)

<details>
<summary>natural_image</summary>

3D protein structure visualization with alpha-helices and beta-sheets, no visible text or labels
</details>

LuxSit-DTZ LuxSit-i-DTZ LuxSit-i-bis-CTZ

Extended Data Fig. 8 | Free-energy profile of DTZ chemiluminescence and MD simulations of proposed protein–intermediate complexes. a, The free-energy profile calculated by density functional theory (DFT) shows triplet oxygen can react directly with the anionic species of DTZ (Int1) through the reactant complex Int2 and TS1. The dioxetane intermediate Int3 then cleaves in an open shell singlet transition state ${}^{055}$ TS2 to form excited intermediate Int4\*, which rapidly extrudes $CO_{2}$ and forms the emissive product Int5. Note: either Int4\* or Int5\* emit in the observed region, but the lifetime of Int4\* is very short and likely completely converts to Int5\* before emission. b, Int2 and Int3 were docked into both LuxSit and LuxSit-i and the bindings were evaluated by molecular dynamics (MD). The distances between His98 to O1 (top row) and Arg65 to N1 (bottom row) of the substrate were plotted throughout 500 ns MD

simulations. LuxSit-i (blue trace) binds Int2' (middle) considerably better than LuxSit does (red trace), suggesting that the mutations of LuxSit-i provide a binding pocket more complimentary to TS1. This binding orientation brings N1 of the substrate much closer to Arg65, providing better charge stabilization for the high energy transition state. c, Docking of the peroxide anion form of bis-CTZ into the pocket of LuxSit-i; blue overlay represents DTZ in the original design model. During MD simulation, the added benzylic carbon of bis-CTZ (green trace) disrupts the shape complementarity between LuxSit-i and the transition states (TS1 and TS2), reducing the charge stabilization by Arg65. This charge stabilization is necessary for the reaction to proceed, explaining the high substrate specificity of LuxSit-i for DTZ over bis-CTZ.

a   
![](images/6d438ff7139c44fd5b6c9381ce91caa625b2adc3a808d3ffed4352b9ae55a700.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy image showing blue-stained cell nuclei against a dark background, labeled 'Untargeted' (no additional text or symbols)
</details>

![](images/f686f05f224150056ca6eb450fbdf3972fb227c95d0b155d0f82b31017ab8e69.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy image showing blue-stained cell nuclei against a dark background, labeled 'Nucleus' in top-left corner
</details>

![](images/ea7b88fd198b373723e25dc6ecf3af467d697be9629eb9de80f811690d009e93.jpg)

<details>
<summary>natural_image</summary>

Microscopic image of cellular structures labeled 'Plasma membrane' (no additional text or symbols)
</details>

![](images/fa248c0404e77a6a37f0e4b37b3197830546f7d60ca287b085d8e3f023632362.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy image showing Mitochondria-labeled cells (no text or symbols present)
</details>

b   
![](images/7b241303ca0e811dfd47f750895ad017ce9386a8fd7fba05e56739640603c60a.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy image showing blue-stained cell nuclei under 'Untargeted' condition (no text or symbols)
</details>

![](images/95db99fb364080eb22ab66dc7332ddcfaad3641e72bd9eb590b5cd146c5048f0.jpg)

<details>
<summary>natural_image</summary>

Fluorescent microscopy image of a single cell labeled 'Nucleus' with blue nuclear staining (no additional text or symbols)
</details>

![](images/194c39660d81eb3d1f8594cd5400299480e795f481969251fc9edceee875a932.jpg)

<details>
<summary>natural_image</summary>

Fluorescent microscopy image of a single cell labeled 'Plasma membrane' with blue emission, against a black background (no additional text or symbols)
</details>

![](images/06bac4599bf356573cfef5e717a93a8ceca6e5d8733d85920e142bc39e59fd1c.jpg)

<details>
<summary>natural_image</summary>

Fluorescence microscopy image showing Mitochondria protein expression (no text or symbols present)
</details>

C   
![](images/b6a691407b97f67ac951c43687f34bf0a10dd141fa0dae22c3f382abcc3773ef.jpg)

<details>
<summary>bar</summary>

| Condition   | Luminescence Intensity |
| ----------- | ---------------------- |
| Untargeted  | 1×10⁷                 |
| H2B         | 1×10⁷                 |
| DAKAP       | 1×10⁷                 |
| CAAX        | 1×10⁷                 |
| Control     | 1×10⁴                 |
</details>

d   
![](images/4740b28c2d4192d4eff2409694ad23f0dfdbb8d1e0aea4af6a9afa9cb2dd0d83.jpg)

<details>
<summary>bar</summary>

| Condition   | Luminescence Intensity |
| ----------- | ---------------------- |
| Untargeted  | 10^6                   |
| H2B         | 10^5                   |
| DAKAP       | 10^6                   |
| CAAX        | 10^6                   |
| Control     | 10^4                   |
</details>

e   
![](images/23f215ec398332700cb5af23ab635f335ea721cf93584a28004aee9ced3954f5.jpg)

<details>
<summary>line</summary>

| Wavelength (nm) | Normalized Luminescence % |
| --------------- | ------------------------- |
| 300             | 0                         |
| 400             | 0                         |
| 500             | 100                       |
| 600             | 20                        |
| 700             | 0                         |
</details>

f   
![](images/803f6751da5085ec818d085afe5857e1118d8aa60ad2191018ef57767555848e.jpg)

<details>
<summary>bar</summary>

| Category | Normalized Luminescence % |
| -------- | ------------------------- |
| CTZ      | 0                         |
| bis-CTZ  | 0                         |
| f-CTZ    | 0                         |
| e-CTZ    | 0                         |
| v-CTZ    | 0                         |
| FRZ      | 0                         |
| h-CTZ    | 0                         |
| DTZ      | 100                       |
</details>

g

![](images/d19e5f7f68b761d8481c5d941ca0032e588d9c3502bc5a79ae67199398b88976.jpg)

<details>
<summary>bar</summary>

| Category | Normalized Luminescence % |
| -------- | ------------------------- |
| CTZ      | 0                         |
| bis-CTZ  | 0                         |
| f-CTZ    | 0                         |
| e-CTZ    | 0                         |
| v-CTZ    | 0                         |
| FRZ      | 0                         |
| h-CTZ    | 0                         |
| DTZ      | 100                       |
</details>

h   
![](images/c7169d06004fb7e0832de5e83653157d61e670e7f8f3871c5d821aabeb5b0916.jpg)

<details>
<summary>line</summary>

| Distance from start of cell (µm) | Normalized Intensity of pixels |
| -------------------------------- | ------------------------------ |
| -10                              | 1.0                            |
| -5                               | 1.0                            |
| 0                                | 1.4                            |
| 5                                | 2.2                            |
| 10                               | 1.3                            |
| 15                               | 1.1                            |
| 20                               | 1.0                            |
</details>

Extended Data Fig. 9 | Expression, localization and luminescence activity of LuxSit-i in live HEK293T and HeLa cells. a,b, Fluorescence imaging of live a, HEK293T and b, HeLa cells expressing LuxSit-i-mTagBFP2, which is untargeted or localized to the nucleus (Histone2B), plasma membrane (KRasCAAX), or mitochondria (DAKAP) cellular compartments. Scale bar: $10\mu \mathrm{m}$ . c,d, Luminescence signals were measured with 15,000 intact c, HEK293T or d, HeLa cells in the presence of $25\mu \mathrm{M}$ DTZ in DPBS. Transfection efficiencies range from $60 - 70\%$ for HEK293T cells and $5 - 10\%$ for HeLa cells. e, Luminescence emission spectra acquired from LuxSit-i expressing HEK293T cells is consistent with the   
emission spectra of recombinant LuxSit-i purified from E. coli. f, g, Luminescence signals were measured with 15,000 f, intact LuxSit-i expressing HEK293T cells or g, cell lysate in the presence of 25 $\mu$ M indicated substrate in DPBS. Luminescence intensities were normalized to DTZ signal, showing high DTZ specificity over other substrates in cell-based assays. Data were shown as total luminescence signal over the first 20 min ± s.d. (n = 3). h, Normalized luminescence intensity profile of lines traversing across different cells (n = 10) of main Fig. 3c luminescence image; grey lines represent untransfected cells. Error bars represent ± SEM.

a   
![](images/95b9c5f7905b36d97fbdb4a95ddba081bde3394cf0d3f90192e6559c9b1b71af.jpg)

<details>
<summary>line</summary>

| X Value | Luminescence @ 528/20 Channel | Luminescence @ 390/35 Channel |
|---------|-------------------------------|-------------------------------|
| 0       | 6.0×10⁵                       | 2.0×10⁵                       |
| 50      | 3.0×10⁵                       | 1.0×10⁵                       |
| 75      | 1.5×10⁵                       | 5.0×10⁴                       |
| 100     | 0.0                           | 0.0                           |
</details>

b

![](images/791d4b1df4d25c4e69896188cfbdc514a2d56ba7b68a811232e3598876a22ec5.jpg)

C   
![](images/dc9fde92ed4c697025906b939cb5b74cfd4ea01c6b350454a82b0d0f232e1054.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
    A["Beaker with orange spheres"] -->|Cotransfection| B["Membrane with repeating units"]
    B -->|Induction with FSK or TNFa| C["Beaker with pink spheres"]
    C -->|Add PP or/and DTZ| D["Final product with blue dots"]
    
    subgraph Treatment Pathway
        E["CRE"] --> F["RLuc"]
        G["NFKB"] --> H["LuxSit-i"]
        I["CMV"] --> J["CyOFP"]
    end
```
</details>

d   
![](images/a92ff042948c7655f5f94b1ee039704012a2ec2aa79f923dd934693cb2401976.jpg)

<details>
<summary>bar</summary>

| Condition | Add PP Fold-of-Activation | Add DTZ Fold-of-Activation |
| --------- | -------------------------- | --------------------------- |
| FSK (RLuc) - | 12.5                       | 15.0                        |
| FSK (RLuc) + | 1.0                        | 1.5                         |
| TNFα (LuxSit-i) - | 1.0                      | 1.0                         |
| TNFα (LuxSit-i) + | 1.0                      | 1.0                         |
</details>

e

![](images/fdc615f6dc33f7977e5005cde4b530e93284480ad28c35eac024f6416bf31095.jpg)

<details>
<summary>bar</summary>

| FSK (RLuc) | TNFα (LuxSit-i) | Fold-of-Activation |
| ---------- | --------------- | ------------------- |
| +          | -               | 12.0                |
| -          | -               | 1.0                 |
| -          | +               | 1.0                 |
| +          | -               | 1.0                 |
| -          | +               | 9.0                 |
| -          | -               | 1.0                 |
| -          | +               | 1.0                 |
| -          | -               | 1.0                 |
| 395±35 nm  | -               | 12.0                |
| 528±20 nm  | -               | 9.0                 |
</details>

Extended Data Fig. 10 | Substrate specificity of LuxSit-i and spectrally resolved luciferase–luciferin pairs allow multiplexed bioassay. a, The orthogonality relationship between LuxSit-i-DTZ and RLuc-PP-CTZ (Prolume Purple, methoxy e-Coelenterazine) luminescent pairs. Indicated percentages of each luciferase were mixed at different ratios totalling 100%. After the addition of both 25 $\mu$ M DTZ and PP-CTZ substrates, filtered light from 528/20 and 390/35 channels were measured simultaneously. b, Heat map shows the luminescence signal for individual luciferase (100 nM) or 1:1 mixture in the presence of the cognate or non-cognate (DTZ or PP-CTZ or both) substrates. Response signals were acquired by a Neo2 plate reader with 528/20 and   
390/35 nm filters simultaneously. c, Multiplex luciferase assay in live HEK293T after co-transfection of CRE-RLuc, NF $\kappa$ B-LuxSit-i, and CMV-CyOFP plasmids and stimulation by Forskolin (FSK) or human TNF. d, e, 15,000 intact cells were assayed (see Supplementary Methods) by either d, substrate-resolved or e, spectrally resolved modes after adding DTZ, PP-CTZ, or both DTZ and PP-CTZ in DPBS without cell lysis. Area scanning of the CyOFP fluorescence signal was used to estimate cell numbers and transfection efficiency. The reported unit was RLU/a.u.; relative light units/fluorescence intensity measurements at Ex./Em. = 480/580 nm. All data were normalized to the corresponding non-stimulated control. Data are presented as mean ± s.d. (n = 3).

# Reporting Summary

Nature Portfolio wishes to improve the reproducibility of the work that we publish. This form provides structure for consistency and transparency in reporting. For further information on Nature Portfolio policies, see our Editorial Policies and the Editorial Policy Checklist.

# Statistics

For all statistical analyses, confirm that the following items are present in the figure legend, table legend, main text, or Methods section.

n/a Confirmed

☐ The exact sample size (n) for each experimental group/condition, given as a discrete number and unit of measurement   
☐ A statement on whether measurements were taken from distinct samples or whether the same sample was measured repeatedly   
The statistical test(s) used AND whether they are one- or two-sided Only common tests should be described solely by name; describe more complex techniques in the Methods section.

☒ | □ A description of all covariates tested

☒ | □ A description of any assumptions or corrections, such as tests of normality and adjustment for multiple comparisons

A full description of the statistical parameters including central tendency (e.g. means) or other basic estimates (e.g. regression coefficient) AND variation (e.g. standard deviation) or associated estimates of uncertainty (e.g. confidence intervals)

For null hypothesis testing, the test statistic (e.g. $F, t, r$ ) with confidence intervals, effect sizes, degrees of freedom and $P$ value noted Give $P$ values as exact values whenever suitable.

For Bayesian analysis, information on the choice of priors and Markov chain Monte Carlo settings

☒☐ For hierarchical and complex designs, identification of the appropriate level for tests and full reporting of outcomes

Estimates of effect sizes (e.g. Cohen's $d$ , Pearson's $r$ ), indicating how they were calculated

Our web collection on statistics for biologists contains articles on many of the points above.

# Software and code

Policy information about availability of computer code

Data collection

The Rosetta macromolecular modelling suite (https://www.rosettacommons.org) is freely available to academic and non-commercial users. Commercial licences for the suite are available through the University of Washington Technology Transfer Office.

The source code for RIF docking implementation is freely available at https://github.com/rifdock/rifdock.

All relevant scripts and an accompanying Jupiter notebook for family-wide hallucination scaffold generation are available here: https://files.ipd.uw.edu/pub/luxSit/scaffold\_generation.tar.gz

All generated scaffolds are available here: https://files.ipd.uw.edu/pub/luxSit/scaffolds.tar.gz

Design scripts for active LuxSit are available here: https://files.ipd.uw.edu/pub/luxSit/luciferase\_designs\_methods.zip

Data analysis

The molecular mass of each protein was deconvoluted by Bioconfirm software (10.0) using a total entropy algorithm. Microscopic fluorescence and luminescence images were analyzed using NIS Elements 5.30 software. Data were analyzed and plotted using GraphPad Prism 8, Python 3.8, DNAWorks2.0, seaborn0.12.1, and matplotlib3.6.2.

For manuscripts utilizing custom algorithms or software that are central to the research but not yet described in published literature, software must be made available to editors and reviewers. We strongly encourage code deposition in a community repository (e.g. GitHub). See the Nature Portfolio guidelines for submitting code & software for further information.

Policy information about availability of data

All manuscripts must include a data availability statement. This statement should provide the following information, where applicable:

- Accession codes, unique identifiers, or web links for publicly available datasets   
- A description of any restrictions on data availability   
- For clinical datasets or third party data, please ensure that the statement adheres to our policy

Source data for Fig. 2, 3, and 4 are available online. The gene sequence for LuxSit-i has been deposited to GenBank under the accession number OP820699. Design models of LuxSit and LuxSit-i are available online in LuxSit\_models.zip. Codon-optimized plasmids encoding LuxSit-i for bacterial and mammalian expression are available through Addgene.

# Human research participants

Policy information about studies involving human research participants and Sex and Gender in Research.

<table><tr><td>Reporting on sex and gender</td><td>N/A</td></tr><tr><td>Population characteristics</td><td>N/A</td></tr><tr><td>Recruitment</td><td>N/A</td></tr><tr><td>Ethics oversight</td><td>N/A</td></tr></table>

Note that full information on the approval of the study protocol must also be provided in the manuscript.

# Field-specific reporting

Please select the one below that is the best fit for your research. If you are not sure, read the appropriate sections before making your selection.

Life sciences

□ Behavioural & social sciences

☐ Ecological, evolutionary & environmental sciences

For a reference copy of the document with all sections, see nature.com/documents/nr-reporting-summary-flat.pdf

# Life sciences study design

All studies must disclose on these points even when the disclosure is negative.

<table><tr><td>Sample size</td><td>No statistical methods were used to pre-determine the sample size. The number of designs we ordered is limited by the availability of adaptor pairs and the size of Oligo pool.</td></tr><tr><td>Data exclusions</td><td>No sample was excluded from the data analysis.</td></tr><tr><td>Replication</td><td>Results were reproduced using different batches of pure proteins on different days. Coomassie-stained SDS PAGE gels were done at least twice for each experiment. Microscopic fluorescence and luminescence images were repeated in biological triplicate with similar results.</td></tr><tr><td>Randomization</td><td>For the cellular imaging and assay, cells were randomly separated into experimental groups.</td></tr><tr><td>Blinding</td><td>Researchers were not blinded to the experiments described in this study.</td></tr></table>

# Reporting for specific materials, systems and methods

We require information from authors about some types of materials, experimental systems and methods used in many studies. Here, indicate whether each material, system or method listed is relevant to your study. If you are not sure if a list item applies to your research, read the appropriate section before selecting a response.

Materials & experimental systems 

<table><tr><td>n/a</td><td>Involved in the study</td></tr><tr><td>☒</td><td>Antibodies</td></tr><tr><td>☐</td><td>Eukaryotic cell lines</td></tr><tr><td>☒</td><td>Palaeontology and archaeology</td></tr><tr><td>☒</td><td>Animals and other organisms</td></tr><tr><td>☒</td><td>Clinical data</td></tr><tr><td>☒</td><td>Dual use research of concern</td></tr></table>

Methods 

<table><tr><td>n/a</td><td>Involved in the study</td></tr><tr><td>☒</td><td>☐ ChIP-seq</td></tr><tr><td>☒</td><td>☐ Flow cytometry</td></tr><tr><td>☒</td><td>☐ MRI-based neuroimaging</td></tr></table>

Eukaryotic cell lines   
Policy information about cell lines and Sex and Gender in Research 

<table><tr><td>Cell line source(s)</td><td>HEK293T (ATCC, CRL-11268) and HeLa (ATCC, CCL-2)</td></tr><tr><td>Authentication</td><td>Authenticated by vendors. Cells were not authenticated in the lab</td></tr><tr><td>Mycoplasma contamination</td><td>All cells were tested negative for Mycoplasma by the provider, and it was not further confirmed in the lab.</td></tr><tr><td>Commonly misidentified lines (See ICLAC register)</td><td>no commonly misidentified cell lines were used in the study</td></tr></table>