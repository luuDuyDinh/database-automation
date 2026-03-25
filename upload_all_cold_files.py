import os
import csv
from google.cloud import storage

# =========================================
# CONFIG
# =========================================
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Automate test\gcp-key.json"

BUCKET_NAME = "prt-archive-james-test"
COLD_DATA_CSV = r"C:\Automate test\cold_data.csv"
UPDATED_CSV = r"C:\Automate test\cold_data_uploaded.csv"


def upload_file(bucket_name, source_file):
    client = storage.Client()
    bucket = client.bucket(bucket_name)

    blob_name = os.path.basename(source_file)
    blob = bucket.blob(blob_name)
    blob.upload_from_filename(source_file)

    return f"gs://{bucket_name}/{blob_name}"


def main():
    updated_rows = []

    with open(COLD_DATA_CSV, mode="r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames.copy()

        if "cloud_path" not in fieldnames:
            fieldnames.append("cloud_path")

        for row in reader:
            file_path = row["full_path"]

            if not os.path.exists(file_path):
                print(f"Missing file: {file_path}")
                row["notes"] = "File not found"
                row["cloud_path"] = ""
                updated_rows.append(row)
                continue

            try:
                cloud_path = upload_file(BUCKET_NAME, file_path)
                print(f"Uploaded: {file_path} -> {cloud_path}")

                row["storage_location"] = "cloud"
                row["cloud_path"] = cloud_path
                row["notes"] = "Uploaded successfully"

            except Exception as e:
                print(f"Failed: {file_path}")
                print(f"Reason: {e}")
                row["cloud_path"] = ""
                row["notes"] = f"Upload failed: {e}"

            updated_rows.append(row)

    with open(UPDATED_CSV, mode="w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_rows)

    print(f"\nDone. Updated file saved at: {UPDATED_CSV}")


if __name__ == "__main__":
    main()
    
    