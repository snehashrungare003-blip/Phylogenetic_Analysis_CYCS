
from Bio import SeqIO
from pathlib import Path
import csv

# Directory containing the FASTA files
folder = Path(__file__).parent

# Standard and ambiguous amino-acid characters
valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWYBXZJUO")

# Detect FASTA files
fasta_files = sorted(folder.glob("*.fasta"))

results = []

print("\nCYCS SEQUENCE VALIDATION REPORT")
print("=" * 55)

for file in fasta_files:
    try:
        records = list(SeqIO.parse(file, "fasta"))

        if not records:
            results.append([
                file.name, 0, 0, "FAIL", "No sequences found"
            ])
            continue

        file_status = "PASS"

        for record in records:
            sequence = str(record.seq).upper()
            allowed_characters = valid_amino_acids | {"-"}
            invalid = set(sequence) - allowed_characters

            if not sequence:
                status = "FAIL"
                message = "Empty sequence"

            elif invalid:
                status = "FAIL"
                message = f"Invalid characters: {sorted(invalid)}"

            else:
                status = "PASS"
                message = "Valid protein sequence"

            if status == "FAIL":
                file_status = "FAIL"

            results.append([
                file.name,
                record.id,
                len(sequence),
                status,
                message
            ])

            print(f"\nFile: {file.name}")
            print(f"Sequence ID: {record.id}")
            print(f"Length: {len(sequence)}")
            print(f"Status: {status}")
            print(f"Message: {message}")

    except Exception as error:
        results.append([
            file.name, "N/A", 0, "ERROR", str(error)
        ])

# Export validation results
report = folder / "CYCS_validation_report.csv"

with open(report, "w", newline="", encoding="utf-8") as output:
    writer = csv.writer(output)
    writer.writerow([
        "Filename",
        "Sequence_ID",
        "Sequence_Length",
        "Status",
        "Message"
    ])
    writer.writerows(results)

print("\n" + "=" * 55)
print("Total FASTA files:", len(fasta_files))
print("Total sequences checked:", len(results))
print("Validation report saved:", report.name)
print("\nValidation completed.")
