from airflow import DAG
from datetime import timedelta,datetime
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator



default_args={
'owner':'obere',
'retries':5,
'retry_delay': timedelta(minutes=5)
}

with DAG(
dag_id='dag_with_cron',
default_args=default_args,
start_date=datetime(2025,6,1),
schedule='0 0 * * *',
catchup=True

) as dag:
    task1=BashOperator(
        task_id='task1',
        bash_command='echo Hello'
    )

task1