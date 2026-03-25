import csv

# =========================================
# INPUT METADATA FILE
# =========================================
INPUT_CSV = r"C:\Automate test\metadata_index.csv"

# =========================================
# OUTPUT FILE FOR COLD DATA
# =========================================
OUTPUT_CSV = r"C:\Automate test\cold_data.csv"


def main():
    print("Filtering cold data...")

    cold_rows = []

    with open(INPUT_CSV, mode="r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row in reader:
            if row["category"].lower() == "cold":
                cold_rows.append(row)

    print(f"Total cold files found: {len(cold_rows)}")

    # Write to new CSV
    with open(OUTPUT_CSV, mode="w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(cold_rows)

    print(f"Cold data file created at: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
    