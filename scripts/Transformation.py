from pathlib import Path

import pandas as pd


MODULE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = (
    MODULE_DIR.parents[1]
    if MODULE_DIR.name == "dags" and MODULE_DIR.parent.name == "airflow"
    else MODULE_DIR.parent
)
RAW_DATA_DIR = PROJECT_ROOT / "dataset" / "raw"
CLEAN_DATA_DIR = PROJECT_ROOT / "dataset" / "clean"


def run_transformation():
    source = RAW_DATA_DIR / "zipco_transaction.csv"
    data = pd.read_csv(source)
    # Data cleaning and transformation
    # Remove duplicatees
    data.drop_duplicates(inplace=True)

    # missing values (filling missing values with the mean or median)
    numeric_columns = data.select_dtypes(include=['float64', 'int64']).columns
    for col in numeric_columns:
        data.fillna({col: data[col].mean()}, inplace=True)

    # Handle missing values (fill missing string/object values with 'unknown')
    string_columns = data.select_dtypes(include=['object']).columns
    for col in string_columns:
        data.fillna({col: 'unknown'}, inplace=True)

    # Cleaning date column assigninhg the correct data type
    data['Date'] = pd.to_datetime(data['Date'], errors='coerce')

    #creating fact and dimension tables
    # Create Products Table
    products = data[['ProductName', 'UnitPrice']].drop_duplicates().reset_index(drop=True)
    products.index.name = 'ProductID'
    products = products.reset_index()

    # Create Customers Table
    customers = data[['CustomerName', 'CustomerAddress', 'Customer_PhoneNumber', 'CustomerEmail']].drop_duplicates().reset_index(drop=True)
    customers.index.name = 'CustomerID'
    customers = customers.reset_index()

    # Create Staff Table
    staff = data[['Staff_Name', 'Staff_Email']].drop_duplicates().reset_index(drop=True)
    staff.index.name = 'StaffID'
    staff = staff.reset_index()

    # Create Transaction Table
    transactions = data.merge(products, on = ['ProductName', 'UnitPrice'], how='left') \
                    .merge(customers, on = ['CustomerName', 'CustomerAddress', 'Customer_PhoneNumber', 'CustomerEmail'], how='left') \
                    .merge(staff, on= ['Staff_Name', 'Staff_Email'], how='left')
    transactions.index.name = 'TransactionID'
    transactions = transactions.reset_index() \
                            [['TransactionID', 'Date', 'ProductID', 'CustomerID', 'StaffID', 'Quantity', 'StoreLocation', 'PaymentType', \
                                    'PromotionApplied', 'Weather', 'Temperature', 'StaffPerformanceRating', 'CustomerFeedback', \
                                    'DeliveryTime_min', 'OrderType', 'DayOfWeek', 'TotalSales']]

    # save data as csv files
    CLEAN_DATA_DIR.mkdir(parents=True, exist_ok=True)
    data.to_csv(CLEAN_DATA_DIR / 'clean_data.csv', index=False)
    products.to_csv(CLEAN_DATA_DIR / 'products.csv', index=False)
    customers.to_csv(CLEAN_DATA_DIR / 'customers.csv', index=False)
    staff.to_csv(CLEAN_DATA_DIR / 'staff.csv', index=False)
    transactions.to_csv(CLEAN_DATA_DIR / 'transactions.csv', index=False)

    print('Data cleaning and transformation completed successfully')
    
