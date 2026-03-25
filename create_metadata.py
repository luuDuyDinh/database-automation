import os
import csv
from datetime import datetime

# =========================================
# 1. ROOT FOLDER TO SCAN
# =========================================
ROOT_FOLDER = r"C:\Automate test\stored programs"

# =========================================
# 2. OUTPUT CSV FILE
# =========================================
OUTPUT_CSV = r"C:\Automate test\metadata_index.csv"

# =========================================
# 3. CLASSIFICATION RULES
# Hot   = modified within 3 years
# Warm  = modified within 3 - 5 years
# Cold  = modified more than 5 years ago
# =========================================
def classify_file(modified_time: datetime) -> str:
    years_old = (datetime.now() - modified_time).days / 365

    if years_old <= 3:
        return "hot"
    elif years_old <= 5:
        return "warm"
    else:
        return "cold"

# =========================================
# 4. SCAN FILES AND BUILD METADATA
# =========================================
rows = []

for root, dirs, files in os.walk(ROOT_FOLDER):
    for file in files:
        file_path = os.path.join(root, file)

        try:
            stat = os.stat(file_path)

            created_date = datetime.fromtimestamp(stat.st_ctime)
            modified_date = datetime.fromtimestamp(stat.st_mtime)
            file_size_mb = round(stat.st_size / (1024 * 1024), 2)

            _, file_extension = os.path.splitext(file)
            category = classify_file(modified_date)

            rows.append({
                "file_name": file,
                "file_extension": file_extension.lower(),
                "full_path": file_path,
                "folder_path": root,
                "file_size_mb": file_size_mb,
                "created_date": created_date.strftime("%Y-%m-%d %H:%M:%S"),
                "modified_date": modified_date.strftime("%Y-%m-%d %H:%M:%S"),
                "category": category,
                "storage_location": "local",
                "notes": ""
            })

        except Exception as e:
            print(f"Could not process: {file_path}")
            print(f"Reason: {e}")

# =========================================
# 5. SAVE TO CSV
# =========================================
fieldnames = [
    "file_name",
    "file_extension",
    "full_path",
    "folder_path",
    "file_size_mb",
    "created_date",
    "modified_date",
    "category",
    "storage_location",
    "notes"
]

with open(OUTPUT_CSV, mode="w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Done. Metadata file created at: {OUTPUT_CSV}")
print(f"Total files scanned: {len(rows)}")
