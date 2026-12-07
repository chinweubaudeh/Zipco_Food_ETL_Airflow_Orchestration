import pandas as pd


# Data extraction
def run_extraction():
    try:
        data=pd.read_csv(r"Zipco_food_ETL_airflow_orchestration\zipco_transaction.csv")
        print("Data extraction successful")
        return data
    except Exception as e:
        print(f"Error occurred while extracting data: {e}")
        return None