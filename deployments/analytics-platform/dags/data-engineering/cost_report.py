"""Weekly cost report.

Work in progress — hidden by the sibling .airflowignore until release-ready.
"""

from datetime import datetime

from airflow.decorators import dag, task


@dag(
    dag_id="cost_report",
    schedule="@weekly",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["team:data-engineering", "status:wip"],
)
def cost_report():
    @task
    def todo() -> None:
        raise NotImplementedError("Not yet implemented.")

    todo()


cost_report()
