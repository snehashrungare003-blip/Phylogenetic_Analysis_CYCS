# Comparative Phylogenetic Analysis of Cytochrome c (CYCS) Across 10 Species

## Project Overview

This project explores the evolutionary relationships of cytochrome c (CYCS) protein sequences across 10 diverse species using computational bioinformatics approaches.

Cytochrome c is a conserved mitochondrial protein involved in the electron transport chain and plays an important role in cellular respiration. Its evolutionary conservation makes it a useful molecular marker for comparative sequence and phylogenetic studies.

The project involves protein sequence retrieval, sequence validation, sequence processing, multiple sequence alignment, evolutionary model selection, Maximum Likelihood phylogenetic reconstruction, and bootstrap analysis.

## Aim

To compare cytochrome c protein sequences from 10 species and investigate their evolutionary relationships using multiple sequence alignment and phylogenetic analysis.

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
- **MEGA 12:** Amino acid substitution model selection and Maximum Likelihood phylogenetic analysis.
- **iTOL:** Phylogenetic tree visualization.

## Methodology

1. **Sequence Retrieval:** CYCS protein sequences were retrieved from the NCBI Protein database for 10 selected species.
2. **Sequence Validation:** Python and Biopython were used to inspect FASTA records, sequence lengths, and amino acid characters.
3. **Sequence Processing:** Individual FASTA records were combined, and sequence headers were standardized using scientific species names.
4. **Multiple Sequence Alignment:** Clustal Omega was used to align the 10 protein sequences.
5. **Evolutionary Model Selection:** Amino acid substitution models were evaluated in MEGA 12. Dayhoff+I was identified as the best-fitting model based on the reported model-selection results.
6. **Phylogenetic Reconstruction:** A Maximum Likelihood phylogenetic tree was constructed using the selected evolutionary model settings.
7. **Bootstrap Analysis:** A total of 1,000 bootstrap replicates were performed to assess the stability of the recovered groupings.
8. **Tree Visualization:** The phylogenetic tree was examined using MEGA Tree Explorer and exported in Newick format.

## Results

- Ten CYCS protein sequences were analysed.
- Original protein sequence lengths ranged from 104 to 109 amino acids.
- Multiple sequence alignment produced 110 aligned positions.
- Dayhoff+I was identified as the best-fitting substitution model.
- The reported estimated proportion of invariant sites was approximately 47.14%.
- Maximum Likelihood phylogenetic reconstruction and 1,000 bootstrap replicates were performed.
## Phylogenetic Tree

![CYCS Bootstrap Consensus Tree](04_Images/CYCS_Bootstrap_Consensus_Tree.png)

The tree was reconstructed using the Maximum Likelihood
method with 1,000 bootstrap replicates in MEGA 12.

## Project Report

[Download the complete CYCS Phylogenetic Analysis Report](05_Report/CYCS_Phylogenetic_Analysis_Report.docx)

### Selected Bootstrap Support Values

| Grouping | Bootstrap Support |
|---|---:|
| *Saccharomyces cerevisiae* + *Drosophila melanogaster* | 84.5% |
| *Danio rerio* + *Xenopus tropicalis* | 50.8% |
| *Pan troglodytes* + *Homo sapiens* | 72.9% |
| *Macaca mulatta* grouping with the human–chimpanzee cluster | 97.3% |

Bootstrap values indicate how frequently a grouping was recovered across resampled datasets. They do not represent sequence identity or the probability that a particular evolutionary relationship is true.

## Project Structure

```text
Phylogenetic_Analysis_CYCS/
│
├── 01_Raw_Sequences/
│   ├── 01_Biopython_Sequence_Processing/
│   │   ├── Python sequence-processing scripts
│   │   └── Validation report
│   │
│   └── 02_Manually_Retrieved_Sequences/
│       ├── Individual protein FASTA files
│       ├── Combined sequence FASTA file
│       ├── Scientific-name FASTA file
│       ├── Aligned sequence FASTA file
│       └── Python processing and validation scripts
│
├── 02_Multiple_Sequence_Alignment/
│   └── Multiple sequence alignment files
│
├── 03_Phylogenetic_trees/
│   └── Newick tree files and phylogenetic tree outputs
│
├── 04_Images/
│   └── Phylogenetic tree visualizations and analysis images
│
├── 05_Report/
│   └── CYCS phylogenetic analysis report
│
├── 06_References/
│   └── Project references and supporting resources
│
└── README.md
```

## Limitations

- Cytochrome c is a relatively short and highly conserved protein, which may limit its ability to resolve evolutionary relationships among some species.
- Bootstrap support measures the stability of recovered groupings under resampling and does not establish definitive evolutionary relationships.
- The resulting phylogenetic tree represents relationships inferred from the CYCS protein sequence and should be interpreted as a gene tree rather than a complete species tree.
- The analysis depends on the accuracy and comparability of the selected protein records.

## Learning Outcomes

Through this project, I gained practical experience in:

- Retrieving protein sequences from biological databases.
- Processing and validating FASTA files using Python and Biopython.
- Performing multiple sequence alignment using Clustal Omega.
- Understanding amino acid substitution models.
- Constructing Maximum Likelihood phylogenetic trees.
- Interpreting bootstrap support values.
- Organizing and documenting bioinformatics workflows using Git and GitHub.

## References and Data Sources

1. [NCBI Protein Database](https://www.ncbi.nlm.nih.gov/protein/)
2. [Clustal Omega](https://www.ebi.ac.uk/Tools/msa/clustalo/)
3. [MEGA Software](https://www.megasoftware.net/)
4. [Interactive Tree Of Life (iTOL)](https://itol.embl.de/)
5. [Biopython](https://biopython.org/)

The protein accession identifiers used in this analysis are available in the original FASTA records.

---

**Project Type:** Bioinformatics | Comparative Sequence Analysis | Molecular Evolution

**Project Status:** Completed – sequence analysis, phylogenetic reconstruction and documentation.