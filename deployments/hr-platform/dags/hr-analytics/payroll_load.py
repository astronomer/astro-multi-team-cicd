"""Weekly payroll batch load. HR deployment is isolated for PII governance."""

from datetime import datetime, timedelta

from airflow.decorators import dag, task

DEFAULT_ARGS = {
    "owner": "hr-analytics",
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
}


@dag(
    dag_id="payroll_load",
    description="Weekly payroll batch load into the HR warehouse.",
    schedule="0 5 * * 1",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["team:hr-analytics", "pii"],
)
def payroll_load():
    @task
    def extract() -> dict:
        return {"rows": 0}

    @task
    def load(payload: dict) -> None:
        print(f"[placeholder] Would load {payload} into the HR warehouse.")

    load(extract())


payroll_load()
