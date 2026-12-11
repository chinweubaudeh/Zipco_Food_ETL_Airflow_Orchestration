from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import pythoonOperator        
from Extraction import run_extraction
from Transformation import run_transformation   
from Loading import run_loading 


deafault_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start date': datetime(2024,6, 8),
    'email': 'chinweubaudeh@gmail.com',
    'email_on_failure': True,
    'email_on_retry': True,
    'retries': 1,
    'retries_delay': timedelta(minutes=1)
}


dag = DAG(
    'zipco_food_etl_dag',
    default_args=default_args,
    description='A simple ETL DAG for Zipco Food',
    schedule_interval=timedelta(days=1)
)

extraction = PythonOperator(
    task_id='extraction',
    python_callable=run_extraction, 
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
