
from Bio import SeqIO
from pathlib import Path
import csv

# Folder containing your FASTA files
folder = Path(__file__).parent

# Allowed protein amino acid characters
valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWYBXZJUO*")

# Find all FASTA files
fasta_files = sorted(folder.glob("*.fasta"))

results = []

print("\nCYCS SEQUENCE VALIDATION REPORT")
print("-" * 50)

for file in fasta_files:
    try:
        records = list(SeqIO.parse(file, "fasta"))

        if len(records) != 1:
            results.append([
                file.name, len(records), "CHECK",
                "Expected exactly one sequence"
            ])
            continue

        record = records[0]
        sequence = str(record.seq).upper()

        invalid = set(sequence) - valid_amino_acids

        if len(sequence) == 0:
            status = "FAIL"
            message = "Empty sequence"
        elif invalid:
            status = "FAIL"
            message = f"Invalid characters: {invalid}"
        else:
            status = "PASS"
            message = "Valid protein characters"

        results.append([
            file.name, len(sequence), status, message
        ])

        print(f"\nFile: {file.name}")
        print(f"Sequence length: {len(sequence)}")
        print(f"Status: {status}")
        print(f"Message: {message}")

    except Exception as error:
        results.append([
            file.name, 0, "ERROR", str(error)
        ])

# Save validation report
report = folder / "CYCS_validation_report.csv"

with open(report, "w", newline="") as output:
    writer = csv.writer(output)
    writer.writerow([
        "Filename", "Sequence_Length", "Status", "Message"
    ])
    writer.writerows(results)

print("\n" + "-" * 50)
print("Total FASTA files:", len(fasta_files))
print("Validation report saved:", report.name)
print("\nValidation completed.")
