from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


def start_task():
    print("🚀 DAG iniciada com sucesso!")


def process_task():
    print("⚙️ Processando dados...")
    for i in range(1, 6):
        print(f"Processando item {i}")
    print("✅ Processamento finalizado.")


default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


with DAG(
    dag_id="example_composer_dag",
    description="DAG de exemplo para Cloud Composer",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["example", "composer"],
) as dag:

    start = PythonOperator(
        task_id="start",
        python_callable=start_task,
    )

    process = PythonOperator(
        task_id="process",
        python_callable=process_task,
    )

    start >> process
