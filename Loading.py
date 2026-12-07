# importing the required libraries
import pandas as pd
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import os


# Data loading
def run_loading():
    #Loading dataset
    data = pd.read_csv(r'clean_data.csv')
    products = pd.read_csv(r'products.csv')
    customers = pd.read_csv(r'customers.csv')
    staff = pd.read_csv(r'staff.csv')
    transactions = pd.read_csv(r'transactions.csv')



    # Data loading to Azure Blob Storage
    # Load environment variables from .env file 
    load_dotenv()

    connect_str = os.getenv('AZURE_STORAGE_CONNECTION_STRING')
    container_name = os.getenv('CONTAINER_NAME')

    # create a blobserviceclient object
    blob_service_client = BlobServiceClient.from_connection_string("DefaultEndpointsProtocol=https;AccountName=zipcostorageaccountudeh;AccountKey=Kr0ido+zpajtv6uIhn5pF72qlOal/JOn2q2gl6C1+/kh8ROPOqkhS7qCp9gP/+biAw6nrvkuyC7Q+ASt3X0Ypw==;EndpointSuffix=core.windows.net"
    )
    container_client = blob_service_client.get_container_client('zipcofoodscontainer')

    #Load data t0 Azure Blob Storage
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