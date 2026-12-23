from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from bluesky_etl import run_bluesky_etl

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 12, 22),
    'email': ['airflow@example.com'],
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

dag = DAG(
    'bluesky_dag',
    default_args=default_args,
    description='ETL pipeline to extract Bluesky posts and load to AWS S3',
    schedule_interval=timedelta(days=1),
)

run_etl = PythonOperator(
    task_id='complete_bluesky_etl',
    python_callable=run_bluesky_etl,
    dag=dag,
)

run_etl