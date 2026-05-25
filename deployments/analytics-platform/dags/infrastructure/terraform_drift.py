"""Detect drift between Terraform state and live infrastructure."""

from datetime import datetime, timedelta

from airflow.decorators import dag, task

DEFAULT_ARGS = {
    "owner": "infrastructure",
    "retries": 1,
    "retry_delay": timedelta(minutes=10),
}


@dag(
    dag_id="terraform_drift",
    description="Detect drift between Terraform state and live infrastructure.",
    schedule="0 */6 * * *",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["team:infrastructure", "terraform"],
)
def terraform_drift():
    @task
    def fetch_state() -> str:
        return "tf-state-blob://prod"

    @task
    def diff_against_live(state_uri: str) -> int:
        print(f"[placeholder] Diffing live infra against state at {state_uri}.")
        return 0

    diff_against_live(fetch_state())


terraform_drift()
