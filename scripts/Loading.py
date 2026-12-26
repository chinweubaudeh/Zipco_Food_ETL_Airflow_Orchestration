import os
from pathlib import Path

import pandas as pd
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv


MODULE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = (
    MODULE_DIR.parents[1]
    if MODULE_DIR.name == "dags" and MODULE_DIR.parent.name == "airflow"
    else MODULE_DIR.parent
)
CLEAN_DATA_DIR = PROJECT_ROOT / "dataset" / "clean"


def run_loading():
    data = pd.read_csv(CLEAN_DATA_DIR / 'clean_data.csv')
    products = pd.read_csv(CLEAN_DATA_DIR / 'products.csv')
    customers = pd.read_csv(CLEAN_DATA_DIR / 'customers.csv')
    staff = pd.read_csv(CLEAN_DATA_DIR / 'staff.csv')
    transactions = pd.read_csv(CLEAN_DATA_DIR / 'transactions.csv')

    load_dotenv(PROJECT_ROOT / '.env')
    connect_str = os.getenv('AZURE_STORAGE_CONNECTION_STRING') or os.getenv(
        'AZURE_CONNECTION_STRING_VALUE'
    )
    container_name = os.getenv('CONTAINER_NAME')
    if not connect_str or not container_name:
        raise ValueError(
            'AZURE_STORAGE_CONNECTION_STRING (or AZURE_CONNECTION_STRING_VALUE) '
            'and CONTAINER_NAME must be configured'
        )

    blob_service_client = BlobServiceClient.from_connection_string(connect_str)
    container_client = blob_service_client.get_container_client(container_name)
    files = [
        (data, 'rawdata/clean_data.csv'),
        (products, 'cleandata/products.csv'),
        (customers, 'cleandata/customers.csv'),
        (staff, 'cleandata/staff.csv'),
        (transactions, 'cleandata/transactions.csv')
    ]

    for file, blob_name in files:
        blob_client = container_client.get_blob_client(blob_name)
        output = file.to_csv(index=False)
        blob_client.upload_blob(output, overwrite=True)
        print(f'{blob_name} loaded into Azure Blob storage successfully')
