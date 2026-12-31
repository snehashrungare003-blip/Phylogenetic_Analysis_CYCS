
from Bio import SeqIO
from pathlib import Path

folder = Path(__file__).parent

input_file = folder / "CYCS_all_species.fasta"
output_file = folder / "CYCS_species_names.fasta"

species_names = {
    "NP_001385227.1": "Gallus_gallus",
    "NP_001065289.1": "Pan_troglodytes",
    "KAO3529537.1": "Bos_taurus",
    "NP_001285984.1": "Drosophila_melanogaster",
    "NP_061820.1": "Homo_sapiens",
    "AEP27246.1": "Mus_musculus",
    "XP_028701782.1": "Macaca_mulatta",
    "NP_001008176.1": "Xenopus_tropicalis",
    "NP_012582.1": "Saccharomyces_cerevisiae",
    "NP_001002068.1": "Danio_rerio"
}

records = list(SeqIO.parse(input_file, "fasta"))

if len(records) != 10:
    raise ValueError(f"Expected 10 sequences, found {len(records)}.")

accessions = [record.id for record in records]

if len(set(accessions)) != 10:
    raise ValueError("Duplicate accession IDs detected.")

if set(accessions) != set(species_names):
    raise ValueError("Missing or unexpected accession IDs detected.")

for record in records:
    species = species_names[record.id]
    record.id = species
    record.name = species
    record.description = species

SeqIO.write(records, output_file, "fasta")

print("Species names updated successfully.")
print("Total sequences:", len(records))
print("Output file:", output_file)

for record in records:
    print(record.id, "-", len(record.seq), "amino acids")
