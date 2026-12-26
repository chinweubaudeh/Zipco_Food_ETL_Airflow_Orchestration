from datetime import datetime, timedelta
import sys
from pathlib import Path

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.Extraction import run_extraction
from scripts.Transformation import run_transformation
from scripts.Loading import run_loading


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 6, 8),
    'email': 'chinweubaudeh@gmail.com',
    'email_on_failure': True,
    'email_on_retry': True,
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}


dag = DAG(
    'zipco_food_etl_dag',
    default_args=default_args,
    description='A simple ETL DAG for Zipco Food',
    schedule=timedelta(days=1),
    catchup=False
)

extraction = PythonOperator(
    task_id='extraction',
    python_callable=run_extraction,
    do_xcom_push=False,
    dag=dag
)


transformation = PythonOperator(
    task_id='transformation',
    python_callable=run_transformation,
    dag=dag
)

loading = PythonOperator(
    task_id='loading',
    python_callable=run_loading,
    dag=dag
)

extraction >> transformation >> loading
