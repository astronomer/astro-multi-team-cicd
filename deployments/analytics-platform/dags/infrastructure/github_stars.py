"""Fetch GitHub repo stats via the github_api HTTP connection.

Demonstrates Astro Environment Manager: HTTP connection, Airflow Variables,
and XCom between a classic operator and a TaskFlow task.
"""

from datetime import datetime, timedelta

from airflow.decorators import dag, task
from airflow.providers.http.operators.http import HttpOperator

DEFAULT_ARGS = {
    "owner": "infrastructure",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}


@dag(
    dag_id="github_stars",
    description="Fetch GitHub repo stats via the github_api HTTP connection.",
    schedule=None,
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["team:infrastructure", "demo", "http"],
)
def github_stars():
    fetch_repo_stats = HttpOperator(
        task_id="fetch_repo_stats",
        http_conn_id="github_api",
        endpoint="/repos/{{ var.value.github_repo_owner }}/{{ var.value.github_repo_name }}",
        method="GET",
        response_filter=lambda response: response.json(),
        log_response=True,
    )

    @task
    def print_repo_stats(repo_data: dict) -> None:
        print(f"Repo: {repo_data.get('full_name')}")
        print(f"  Stars: {repo_data.get('stargazers_count'):,}")
        print(f"  Forks: {repo_data.get('forks_count'):,}")
        print(f"  Open issues: {repo_data.get('open_issues_count'):,}")

    print_repo_stats(fetch_repo_stats.output)


github_stars()
