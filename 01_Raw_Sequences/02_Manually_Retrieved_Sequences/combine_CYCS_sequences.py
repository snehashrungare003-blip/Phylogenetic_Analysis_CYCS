
from Bio import SeqIO
from pathlib import Path

folder = Path(__file__).parent

output_file = folder / "CYCS_all_species.fasta"

fasta_files = sorted(folder.glob("*_CYCS.fasta"))

records = []

for file in fasta_files:
    sequence_records = list(SeqIO.parse(file, "fasta"))

    if len(sequence_records) != 1:
        raise ValueError(
            f"{file.name}: Expected exactly one sequence."
        )

    records.append(sequence_records[0])

if len(records) != 10:
    raise ValueError(
        f"Expected 10 sequences, found {len(records)}."
    )

SeqIO.write(records, output_file, "fasta")

print("Combined FASTA file created successfully.")
print("Total sequences:", len(records))
print("Output:", output_file)
