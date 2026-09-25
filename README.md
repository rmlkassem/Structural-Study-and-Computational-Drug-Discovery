# Structure-Based Evaluation and Discovery of Type-II Inhibitors Targeting the DFG-out Conformation of PLK1

A computational structure-based drug discovery project investigating the inactive **DFG-out conformation of Polo-like kinase 1 (PLK1)** as a potential route toward selective Type-II kinase inhibitors.

> **Capstone Project | Kassem Ali Rammal | 2026**

## Overview

Polo-like kinase 1 (PLK1) is a serine/threonine kinase with an essential role in mitotic progression and is frequently overexpressed in multiple cancers. Most reported PLK1 inhibitors target the highly conserved ATP-binding site in the active DFG-in state, which can limit kinase selectivity.

This project explores an alternative strategy: targeting the **inactive DFG-out conformation of PLK1**. Because an experimentally resolved DFG-out PLK1 structure was not available for this study, an inactive-state model was constructed computationally and used for structural analysis, molecular docking, pharmacophore modeling, and virtual screening.

The workflow progressed from characterization of PLK1 and construction of a DFG-out model to evaluation of known Type-I and Type-II inhibitors, followed by a PLK1-specific pharmacophore-guided search for new candidate molecules.

## Research Question

**Can the inactive DFG-out conformation of PLK1 be computationally modeled and exploited to identify structurally distinct candidate Type-II inhibitors?**

## Workflow

```text
PLK1 DFG-in reference structure (2RKU)
                    |
                    v
      Homologous kinase search
          BLASTp + KLIFS
                    |
                    v
       DFG-out template selection
       Aurora A kinase (2C6E)
                    |
                    v
        PLK1 DFG-out modeling
            SWISS-MODEL
                    |
                    v
      Structural / pocket analysis
       DALI + DoGSiteScorer
                    |
                    v
      Sequence & binding-site analysis
          MUSCLE + ChimeraX
                    |
                    v
        Docking protocol validation
       BI2536 redocking to 2RKU
                    |
                    v
        Type-I / Type-II docking
      AutoDock Vina + DOCK
                    |
                    v
   PLK1-specific pharmacophore model
               Apo2ph4
                    |
                    v
          ZINCPharmer screening
             1,362 hits
                    |
                    v
 Drug-likeness, toxicity, diversity,
      docking and ADMET filtering
                    |
                    v
        17 candidate molecules
```

## Methods

### 1. PLK1 structural characterization

The active PLK1 kinase domain structure **2RKU**, resolved at 1.95 Å in complex with BI2536, was used as the principal reference structure. Key kinase elements were characterized, including the DFG motif, HRD motif, hinge region, gatekeeper residue, activation loop, and αC-helix.

Six PLK1-inhibitor structures were also compared to examine the structural conservation of the ATP-binding site.

### 2. DFG-out template identification

Since no experimentally resolved DFG-out PLK1 structure was available for this study, a template-search strategy was developed:

1. BLASTp was used to identify homologous kinases.
2. The top 100 homologous sequences were cross-referenced against **KLIFS** using a custom Python script.
3. Candidate DFG-out structures were filtered by structural resolution, sequence identity, ligand type, and structural context.
4. **Aurora A kinase (PDB: 2C6E)** was selected as the template.

Structural comparison with DALI supported the similarity between PLK1 and Aurora A kinase domains, with a reported **Z-score of 33.9**.

### 3. PLK1 DFG-out modeling

A PLK1 inactive-state model was generated with **SWISS-MODEL**, using PLK1 2RKU as the target sequence and Aurora A 2C6E as the structural template.

The resulting model reproduced the characteristic rearrangement of the DFG motif, involving **Asp194 and Phe195**, and exposed an adjacent hydrophobic region suitable for investigation as a Type-II inhibitor-binding site.

### 4. Binding-pocket analysis

**DoGSiteScorer** identified 17 candidate pockets in the modeled structure. Pocket **P_0** was selected for further investigation based on:

| Property | Value |
| --- | ---: |
| Pocket volume | 1497.47 Å³ |
| Drugability score | 0.81 |

### 5. Sequence and binding-site conservation

PLK1 was compared with:

- PLK2
- PLK3
- PLK4
- PKA
- ABL
- ERK2
- CDK2
- p38 MAPK
- EGFR
- Insulin receptor kinase

MUSCLE alignments and structural inspection were used to examine conserved catalytic residues and potentially distinctive PLK1 binding-site features, including **Cys67, Arg134, and Phe183**.

### 6. Molecular docking

Docking calculations were performed primarily with **AutoDock Vina**, with additional validation using **DOCK**. Structures and interactions were inspected using UCSF Chimera and ChimeraX.

The docking workflow included:

- BI2536 redocking for protocol validation
- ANP docking into the modeled DFG-out state
- docking of 21 known Type-II kinase inhibitors
- docking of approximately 43 ATP-competitive Type-I inhibitors
- PLK1/EGFR cross-docking experiments

### 7. Structure-based pharmacophore modeling

Because known Type-II inhibitors did not consistently reproduce canonical DFG-out interactions in the modeled PLK1 pocket, a receptor-specific strategy was pursued.

**Apo2ph4** was used to dock molecular fragments into the apo binding site, extract recurring pharmacophoric features, and identify spatial interaction hotspots.

The resulting model captured hydrophobic, hydrogen-bond donor/acceptor, aromatic, and ionizable characteristics of the modeled PLK1 DFG-out pocket.

### 8. Virtual screening and filtering

The pharmacophore was screened against the purchasable chemical space available through **ZINCPharmer**, initially retrieving **1,362 molecules**.

Candidates were progressively filtered using pharmacophore fit, physicochemical properties, toxicity predictions, structural diversity, docking, and pharmacokinetic criteria.

```text
ZINCPharmer hits                         1,362
        |
Pharmacophore fit                         993
        |
Lipinski Rule of Five                     962
        |
Veber criteria                            694
        |
Pocket hydrophobicity                     497
        |
Toxicity filtering                        398
        |
Drug-likeness                             354
        |
Structural clustering                     100
        |
Docking score threshold                    94
        |
ADMET / pharmacokinetic filtering
        |
        v
Final candidates                           17
```

## Key Results

### DFG-out PLK1 model

The modeled structure captured the outward rearrangement of **Asp194 and Phe195** and revealed a hydrophobic allosteric region adjacent to the ATP-binding cleft.

Comparison with other DFG-out kinases suggested that the modeled PLK1 pocket differs from canonical Type-II binding sites, including a narrower entrance, fewer hydrogen-bonding opportunities, and the absence of a clearly defined conventional back pocket.

### Docking protocol validation

Redocking of **BI2536** into the PLK1 2RKU crystal structure reproduced the experimental binding pose with a heavy-atom:

**RMSD = 0.645 Å**

This was below the <2.0 Å criterion used in the study for successful pose reproduction.

### Type-II inhibitor behavior

A library of **21 known Type-II kinase inhibitors** was evaluated against the modeled PLK1 DFG-out state.

The compounds generally failed to reproduce the conserved interaction pattern commonly associated with Type-II inhibition in other kinases, particularly around the DFG motif and αC-helix.

This result motivated development of a pharmacophore tailored specifically to the modeled PLK1 DFG-out pocket rather than relying on established Type-II scaffolds from other kinase families.

### Pharmacophore-guided discovery

The Apo2ph4-derived receptor pharmacophore was used for virtual screening and successive filtering.

**1,362 initial hits → 17 final candidate molecules**

The retained molecules satisfied the study's combined pharmacophore, physicochemical, toxicity, chemical-diversity, docking, and predicted pharmacokinetic criteria.

## Main Findings

The study supports several observations:

1. A computational DFG-out model of PLK1 can be constructed using a structurally related kinase as a template.
2. The modeled PLK1 DFG-out pocket differs from classical Type-II binding architectures observed in kinases such as ABL1 and BRAF.
3. Known Type-II scaffolds do not necessarily transfer effectively between kinases.
4. A receptor-specific pharmacophore provides an alternative strategy for exploring the distinctive PLK1 inactive-state pocket.
5. The virtual-screening workflow produced **17 structurally diverse candidate molecules** for subsequent computational and experimental investigation.

## Tools and Resources

| Category | Tools / Resources |
| --- | --- |
| Structural data | RCSB Protein Data Bank |
| Homology search | BLASTp |
| Kinase conformation annotation | KLIFS |
| Structural comparison | DALI |
| Homology modeling | SWISS-MODEL |
| Pocket prediction | DoGSiteScorer |
| Sequence alignment | MUSCLE |
| Structure visualization | UCSF Chimera / ChimeraX |
| Ligand/receptor preparation | AutoDockTools |
| Molecular docking | AutoDock Vina, DOCK |
| Pharmacophore generation | Apo2ph4 |
| Virtual screening | ZINCPharmer |
| Pharmacophore analysis | LigandScout |
| Toxicity / drug-likeness filtering | DataWarrior |
| ADME prediction | SwissADME |
| Scripting | Python |

## Repository Structure

The repository is intended to preserve the major structures, analyses, results, and documentation generated during the capstone project.

```text
.
├── README.md
├── report/
│   └── Capstone_Report.pdf
├── structures/
│   ├── reference/
│   ├── templates/
│   └── PLK1_DFG-out/
├── docking/
│   ├── redocking/
│   ├── type_I/
│   └── type_II/
├── pharmacophore/
│   ├── apo2ph4/
│   └── zincpharmer/
├── screening/
│   ├── initial_hits/
│   └── filtered_candidates/
├── results/
│   ├── tables/
│   └── figures/
├── scripts/
└── docs/
```

> The exact repository organization may evolve as the original capstone files are curated and added.

## Limitations

The DFG-out structure investigated here is a **computational homology model**, not an experimentally determined PLK1 structure. Docking and pharmacophore screening also provide static approximations of molecular recognition and do not fully capture protein flexibility, solvent effects, or binding kinetics.

The 17 compounds should therefore be interpreted as **computational candidates rather than experimentally validated PLK1 inhibitors**.

## Future Work

Natural extensions of the project include:

- molecular dynamics simulations of the modeled PLK1 DFG-out state
- stability analysis of the proposed allosteric pocket
- MD-based analysis of candidate protein-ligand complexes
- binding free-energy calculations
- chemical optimization of promising scaffolds
- biochemical PLK1 inhibition assays
- kinase selectivity profiling
- cellular validation in relevant cancer models

## Project Report

The complete capstone report contains the detailed background, methodology, structural analyses, docking experiments, figures, candidate filtering strategy, discussion, and references used in this study.

See [`report/Capstone_Report.pdf`](report/Capstone_Report.pdf) once the report is added to the repository.

## Author

**Kassem Ali Rammal**  
Bioinformatics / Computational Biology

Capstone Project, 2026

## Academic Supervision

**Dr. Joseph Rebehmed**  
Associate Professor of Bioinformatics

## Disclaimer

This repository documents an academic computational drug-discovery project. The identified molecules are **in silico candidates only** and have not been experimentally validated for PLK1 inhibition, selectivity, safety, or therapeutic efficacy.

## Citation

If you use material from this project, please cite the repository and capstone report. A formal citation can be added here if the project is archived with a persistent identifier such as a DOI.
