
from Bio import SeqIO
from pathlib import Path

folder = Path(__file__).parent
fasta_files = sorted(folder.glob("*.fasta"))

print("\nCYCS SEQUENCE IDENTITY REPORT")
print("=" * 65)

for file in fasta_files:

    print(f"\nFILE: {file.name}")

    try:
        records = list(SeqIO.parse(file, "fasta"))

        if not records:
            print("WARNING: No sequences found.")
            continue

        print("Total sequences:", len(records))

        for record in records:
            sequence = str(record.seq)

            print("\nSequence ID:", record.id)
            print("Description:", record.description)
            print("Length:", len(sequence), "amino acids")
            print("First 40 amino acids:", sequence[:40])
            print("Last 20 amino acids:", sequence[-20:])
            print("-" * 50)

    except Exception as error:
        print("ERROR:", error)

print("\n" + "=" * 65)
print("Sequence inspection completed.")
