"""Sync resource inventory to Snowflake."""

from datetime import datetime, timedelta

from airflow.decorators import dag, task

DEFAULT_ARGS = {
    "owner": "data-engineering",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


@dag(
    dag_id="snowflake_sync",
    description="Sync resource inventory to Snowflake.",
    schedule="0 2 * * *",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["team:data-engineering", "snowflake"],
)
def snowflake_sync():
    @task
    def extract_inventory() -> dict:
        return {"resources_seen": 42}

    @task
    def load_to_snowflake(payload: dict) -> None:
        print(f"[placeholder] Would load {payload} into Snowflake.")

    load_to_snowflake(extract_inventory())


snowflake_sync()
