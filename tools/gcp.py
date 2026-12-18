from io import BytesIO
import json
import pandas as pd
from google.oauth2 import service_account
from google.cloud import storage

def retrieve_json_data_from_gcs(bucket_name: str,
                           file_name: str
                           ) -> dict:
    storage_client = storage.Client.create_anonymous_client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(file_name)
    json_data = blob.download_as_text()
    data = json.loads(json_data)
    return data

def read_csv_from_gcs(bucket_name, file_path):
    """Read a CSV file from Google Cloud Storage into a DataFrame."""

    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(file_path)

    csv_data = blob.download_as_bytes()

    return pd.read_csv(BytesIO(csv_data))
