# astro-multi-team-cicd

A reference pattern for managing multiple teams' DAGs across one or more Astro
deployments in a single repository, with a deployment-agnostic CI/CD pipeline.

## What this demonstrates

- **Multi-team DAG ownership** — each team owns a subfolder under `dags/`. Airflow 3
  scans recursively, so no assembly step is needed.
- **WIP DAG hiding** — each team's `.airflowignore` (Airflow 3 glob syntax) suppresses
  unfinished DAGs without removing them from source control.
- **Deployment-agnostic CI/CD** — one GitHub Actions workflow serves all deployments.
  Adding a new deployment requires no workflow edits.
- **DAG-only vs full-image deploys** — the workflow diffs each deployment folder and
  runs `astro deploy --dags` when only DAG files changed, skipping image rebuilds.
- **Parallel deploys** — a push touching multiple deployments fans out one job per
  deployment via a GitHub Actions matrix.
- **Azure DevOps equivalent** — `.azure-pipelines/azure-pipelines.yml`

## Repository layout

```
deployments/
├── analytics-platform/          # Astro project — analytics workloads
│   ├── Dockerfile
│   ├── requirements.txt
│   └── dags/
│       ├── data-engineering/    # team DAGs + .airflowignore
│       └── infrastructure/      # team DAGs + .airflowignore
└── hr-platform/                 # Astro project — HR workloads (PII-isolated)
    ├── Dockerfile
    ├── requirements.txt
    └── dags/
        └── hr-analytics/        # team DAGs + .airflowignore

.github/workflows/astro-deploy.yml    # GitHub Actions CI/CD
.azure-pipelines/azure-pipelines.yml  # Azure Pipelines equivalent
.azure-pipelines/README.md            # ADO setup guide
```

## How CI/CD works

On every push to `dev`, `uat`, or `main`:

1. **`detect-changes`** diffs `HEAD` against `HEAD~1` and extracts the unique
   top-level folder names under `deployments/` that changed.
2. **`deploy`** fans out one parallel job per changed deployment (matrix strategy).
   Each job:
   - Looks up the deployment ID from the `ASTRO_DEPLOYMENT_IDS` repo variable.
   - Diffs its own folder to decide dags-only (`--dags`) vs full-image deploy.
   - `cd`s into the deployment folder and runs `astro deploy`.

## Setup

### 1. Create Astro deployments

Create three Astro deployments per deployment family — one for each of `dev`,
`uat`, and `main`. Note the deployment ID for each.

### 2. Configure GitHub secrets and variables

| Name | Type | Value |
|---|---|---|
| `ASTRO_API_TOKEN` | **Secret** | Workspace API token (Astro UI → Workspace Settings → API Tokens) |
| `ASTRO_DEPLOYMENT_IDS` | **Variable** (not secret) | JSON — see below |

`ASTRO_DEPLOYMENT_IDS` structure:

```json
{
  "analytics-platform": {
    "dev":  "<deployment-id>",
    "uat":  "<deployment-id>",
    "main": "<deployment-id>"
  },
  "hr-platform": {
    "dev":  "<deployment-id>",
    "uat":  "<deployment-id>",
    "main": "<deployment-id>"
  }
}
```

The top-level key must match the folder name under `deployments/` exactly.

### 3. Adding a new deployment (no workflow edits needed)

1. Create three Astro deployments in the UI (dev/uat/main).
2. Add a key to `ASTRO_DEPLOYMENT_IDS` in the repo variable.
3. Scaffold `deployments/<new-name>/` with `astro dev init`.

### 4. Adding a new team to an existing deployment

1. Create `deployments/<deployment>/dags/<team-name>/`.
2. Add a `.airflowignore` file (copy from an existing team folder).
3. Add DAG files.

## Requirements

- Astro CLI ≥ 1.0
- Astro Runtime 3.x (Airflow 3)
- GitHub Actions **or** Azure DevOps (see `.azure-pipelines/`)
