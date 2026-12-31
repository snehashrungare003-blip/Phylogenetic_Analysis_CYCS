# Comparative Phylogenetic Analysis of Cytochrome c (CYCS) Across 10 Species

## Project Overview

This project investigates the evolutionary relationships of cytochrome c (CYCS) protein sequences across 10 diverse species using bioinformatics tools and phylogenetic analysis.

Cytochrome c is a highly conserved protein involved in the mitochondrial electron transport chain. Its conserved sequence makes it useful for studying evolutionary relationships across different organisms.

The project includes protein sequence retrieval, sequence validation, multiple sequence alignment, evolutionary model selection, Maximum Likelihood phylogenetic tree construction, and bootstrap analysis.

## Aim

To compare cytochrome c protein sequences from 10 species and infer their evolutionary relationships through multiple sequence alignment and phylogenetic analysis.

## Species Included

| No. | Species | Scientific Name |
|---|---|---|
| 1 | Chicken | *Gallus gallus* |
| 2 | Chimpanzee | *Pan troglodytes* |
| 3 | Cow | *Bos taurus* |
| 4 | Fruit fly | *Drosophila melanogaster* |
| 5 | Human | *Homo sapiens* |
| 6 | Mouse | *Mus musculus* |
| 7 | Rhesus macaque | *Macaca mulatta* |
| 8 | Western clawed frog | *Xenopus tropicalis* |
| 9 | Yeast | *Saccharomyces cerevisiae* |
| 10 | Zebrafish | *Danio rerio* |

## Tools and Technologies

- **NCBI Protein Database:** Retrieval of CYCS protein sequences.
- **Python:** Sequence processing and validation.
- **Biopython:** FASTA parsing and sequence manipulation.
- **Clustal Omega:** Multiple Sequence Alignment (MSA).
- **MEGA 12:** Evolutionary model selection and Maximum Likelihood phylogenetic analysis.
- **iTOL:** Phylogenetic tree visualization.

## Methodology

1. **Sequence retrieval:** CYCS protein sequences were collected from the NCBI Protein database for 10 species.
2. **Sequence validation:** Python and Biopython were used to inspect sequence records, lengths, and amino acid characters.
3. **Sequence processing:** Individual FASTA records were combined, and sequence headers were standardized using scientific names.
4. **Multiple Sequence Alignment:** Clustal Omega was used to align the 10 protein sequences.
5. **Evolutionary model selection:** MEGA 12 was used to evaluate amino acid substitution models. Dayhoff+I was selected based on the reported model-selection results.
6. **Phylogenetic reconstruction:** A Maximum Likelihood tree was constructed using the selected amino acid substitution model.
7. **Bootstrap analysis:** 1,000 bootstrap replicates were performed to assess branch support.
8. **Tree visualization:** The resulting phylogenetic tree was examined using MEGA Tree Explorer.

## Results

- A total of 10 CYCS protein sequences were analysed.
- The original protein sequences ranged from 104 to 109 amino acids.
- Multiple sequence alignment produced an alignment of 110 positions.
- Dayhoff+I was the best-fitting model according to the model-selection output.
- The Maximum Likelihood analysis was performed using the Dayhoff substitution model with 47.14% estimated invariant sites.
- Bootstrap analysis identified varying levels of support among the recovered groupings.

### Selected Bootstrap Support Values

| Grouping | Bootstrap Support |
|---|---:|
| *Saccharomyces cerevisiae* + *Drosophila melanogaster* | 84.5% |
| *Danio rerio* + *Xenopus tropicalis* | 50.8% |
| *Pan troglodytes* + *Homo sapiens* | 72.9% |
| *Macaca mulatta* grouping with the human–chimpanzee cluster | 97.3% |

These values represent the frequency with which the corresponding groupings were recovered across bootstrap replicates. They are not percentages of sequence identity.

## Project Structure

```text
Phylogenetic_Analysis_CYCS/
│
├── 01_Raw_Sequences/
│   └── Original protein FASTA sequences and Python scripts
│
├── 02_Multiple_Sequence_Alignment/
│   └── Aligned protein sequence files
│
├── 03_Phylogenetic_trees/
│   └── Newick tree files and bootstrap consensus tree
│
├── 04_Images/
│   └── Phylogenetic tree and analysis screenshots
│
├── 05_Report/
│   └── CYCS phylogenetic analysis report
│
└── README.md
```

## Limitations

- Cytochrome c is a short and highly conserved protein, which can limit its ability to resolve relationships among distantly and closely related species.
- Bootstrap support measures the stability of recovered groupings under resampling and does not establish that a grouping is definitively correct.
- The resulting tree is a gene tree and should not automatically be interpreted as a complete species evolutionary tree.
- The analysis depends on the accuracy and comparability of the selected protein records.

## Learning Outcomes

Through this project, I gained practical experience in:

- Retrieving protein sequences from biological databases.
- Working with FASTA files using Python and Biopython.
- Performing multiple sequence alignment.
- Understanding amino acid substitution models.
- Constructing Maximum Likelihood phylogenetic trees.
- Interpreting bootstrap support values.
- Organizing and documenting a bioinformatics project using Git and GitHub.

## References and Data Sources

1. NCBI Protein Database: https://www.ncbi.nlm.nih.gov/protein/
2. Clustal Omega: https://www.ebi.ac.uk/Tools/msa/clustalo/
3. MEGA Software: https://www.megasoftware.net/
4. iTOL: https://itol.embl.de/
5. Biopython: https://biopython.org/

The protein accession identifiers used in this analysis are documented in the original FASTA records.

---

**Project Type:** Bioinformatics | Comparative Sequence Analysis | Molecular Evolution

**Status:** Analysis completed; project documentation and portfolio organization in progress.