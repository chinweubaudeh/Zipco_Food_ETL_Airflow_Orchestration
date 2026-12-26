from pathlib import Path

import pandas as pd


MODULE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = (
    MODULE_DIR.parents[1]
    if MODULE_DIR.name == "dags" and MODULE_DIR.parent.name == "airflow"
    else MODULE_DIR.parent
)
RAW_DATA_DIR = PROJECT_ROOT / "dataset" / "raw"


def run_extraction():
    source = RAW_DATA_DIR / "zipco_transaction.csv"
    pd.read_csv(source)
    print(f"Data extraction successful: {source}")