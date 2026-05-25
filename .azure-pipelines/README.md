# Azure Pipelines Setup

`azure-pipelines.yml` is a direct port of the GitHub Actions workflow in
`.github/workflows/astro-deploy.yml`. The logic is identical — same two-stage
detect-and-deploy structure, same bash scripts. Adapt the variable group setup
and branch names for your Azure DevOps environment.

## Prerequisites

- An Azure DevOps project with permissions to create pipelines and variable groups
- A Workspace API token from the Astro UI (Workspace Settings → API Tokens)
- One Astro deployment per environment per deployment family (dev/uat/main)
- Branches `dev`, `uat`, and `main` in your Azure Repos

## 1. Create the variable group

Go to **Project Settings → Library → + Variable group**. Name it
`astro-deploy-vars` exactly (the pipeline references this name).

Add two variables:

| Name | Secret? | Value |
|---|---|---|
| `ASTRO_API_TOKEN` | **Yes** (lock icon) | Workspace API token |
| `ASTRO_DEPLOYMENT_IDS` | No | JSON string — see below |

`ASTRO_DEPLOYMENT_IDS` example:

```json
{"analytics-platform":{"dev":"<id>","uat":"<id>","main":"<id>"},"hr-platform":{"dev":"<id>","uat":"<id>","main":"<id>"}}
```

The top-level key must match the folder name under `deployments/` exactly
(case-sensitive). After saving, open **Pipeline permissions** and grant this
pipeline access to the variable group.

## 2. Register the pipeline

1. **Pipelines → New pipeline → Azure Repos Git**
2. Select your repository
3. Choose **Existing Azure Pipelines YAML file**
4. Path: `/.azure-pipelines/azure-pipelines.yml`
5. **Save** (don't run yet — verify the variable group is in place first)

## 3. Adding a new deployment

1. Create three Astro deployments (dev/uat/main) in the Astro UI.
2. Add a top-level key to `ASTRO_DEPLOYMENT_IDS` in the variable group.
3. Scaffold `deployments/<new-name>/` with `astro dev init`.

No changes to the pipeline file.

## 4. Branch policies (instead of CODEOWNERS)

Azure Repos uses path-based required reviewers rather than a `CODEOWNERS` file.

**Repos → Branches → branch policies → Automatically included reviewers → +**

- Path filter: `/deployments/analytics-platform/dags/data-engineering/*`
- Reviewers: the relevant team group
- Set as required to block merges without approval

Configure once per branch and repo; no pipeline changes needed.

