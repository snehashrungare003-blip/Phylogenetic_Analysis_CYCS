
from Bio import SeqIO
from pathlib import Path
from collections import Counter

folder = Path(__file__).parent
fasta_file = folder / "CYCS_all_species.fasta"

records = list(SeqIO.parse(fasta_file, "fasta"))

print("\nFINAL CYCS DATASET VERIFICATION")
print("=" * 60)

print("Total sequences:", len(records))
print("Unique accession IDs:", len(set(r.id for r in records)))

print("\nSEQUENCE SUMMARY")
print("-" * 60)

for record in records:
    sequence = str(record.seq).upper()
    print(
        f"{record.id:20} "
        f"Length: {len(sequence):3} aa "
        f"Description: {record.description}"
    )

print("\nDUPLICATE SEQUENCE CHECK")
print("-" * 60)

sequence_counts = Counter(str(r.seq).upper() for r in records)

duplicates = [
    sequence for sequence, count in sequence_counts.items()
    if count > 1
]

if duplicates:
    print("Identical sequences detected:")
    for sequence in duplicates:
        matching_ids = [
            r.id for r in records
            if str(r.seq).upper() == sequence
        ]
        print(matching_ids)
else:
    print("No completely identical sequences detected.")

print("\nVERIFICATION STATUS")

if len(records) == 10 and len(set(r.id for r in records)) == 10:
    print("PASS: 10 records with 10 unique accession IDs.")
else:
    print("CHECK: Record count or accession IDs need attention.")
