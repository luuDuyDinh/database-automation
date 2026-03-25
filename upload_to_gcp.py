import os
from google.cloud import storage

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Automate test\gcp-key.json"

client = storage.Client()
print("Connected to Google Cloud successfully!")

