<div align="center">

# Unity Catalog & Delta Lake Lab

**Azure Databricks · Unity Catalog · ADLS Gen2 · PySpark · Delta Lake · Auto Loader**

*A compact, code-first practice environment for governing cloud data and exploring Delta table behavior.*

</div>

![Architecture](docs/architecture.svg)

## Overview

I organized this repository around a fictional retail orders dataset to explore how Unity Catalog governs data access across ADLS Gen2, volumes, schemas and Delta tables. Rather than put all exercises in one notebook, I separated the storage setup, ingestion, incremental changes, optimization, cloning and access checks so I can run each part on its own.

I chose **managed Delta tables for curated data** and an **external Unity Catalog volume for incoming CSVs**. This lets me keep a clear boundary between files managed by the storage owner and tables managed by Databricks. I use a managed identity through an Azure Databricks Access Connector instead of embedding storage keys.

**Project status:** The code and synthetic sample data are prepared; local data-validation tests run successfully. I have **not deployed or verified these notebooks in an Azure Databricks workspace**. The external-storage SQL and workflow YAML are configuration examples that require workspace-specific setup.

## What's inside

| Lab | Purpose | Main file |
| :--- | :--- | :--- |
| 00 | Parameterize environment names | [`00_environment.py`](notebooks/00_environment.py) |
| 01 | Managed tables, Delta MERGE and views | [`01_managed_tables.sql`](notebooks/01_managed_tables.sql) |
| 02 | Storage credentials, external locations and volumes | [`02_external_storage.sql`](notebooks/02_external_storage.sql) |
| 03 | Load and validate a small order batch | [`03_ingest_and_quality.py`](notebooks/03_ingest_and_quality.py) |
| 04 | Apply incremental inserts and updates | [`04_merge_updates.py`](notebooks/04_merge_updates.py) |
| 05 | Delta history, time travel, and OPTIMIZE | [`05_delta_operations.sql`](notebooks/05_delta_operations.sql) |
| 06 | Compare deep/shallow clones and build a view | [`06_clone_and_views.sql`](notebooks/06_clone_and_views.sql) |
| 07 | Incrementally discover files with Auto Loader | [`07_autoloader.py`](notebooks/07_autoloader.py) |
| 08 | Inspect Unity Catalog grants | [`08_access_checks.sql`](notebooks/08_access_checks.sql) |

## Architecture

The lab has two ingestion patterns: a direct batch write with a repeatable Delta MERGE, and an independent Auto Loader stream into an append-only table. Both illustrate catalog governance; I haven't combined them into one production pipeline.

## Run locally (no Azure needed)

I keep the sample-data checks independent of Spark so I can test the file shapes and upsert behavior quickly.

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
PYTHONPATH=src pytest -q
PYTHONPATH=src python -m labdata.cli
```

On Windows PowerShell, replace the last two commands with:

```powershell
$env:PYTHONPATH = "src"
pytest -q
python -m labdata.cli
```

Expected local output: `initial=4, new_raw=3, after_upsert=5`. This is a **local check**, not a claim of a completed cloud run.

## Run in Azure Databricks

1. Follow [`docs/SETUP_AZURE.md`](docs/SETUP_AZURE.md) to prepare storage access and permissions.
2. Upload the sample CSVs to the governed Unity Catalog volume.
3. Import the SQL and Python source notebooks into Databricks, or run the SQL commands in the SQL editor. Set the names in widgets and SQL files to match the workspace.
4. Run the labs in the order shown above; I keep the Auto Loader ingestion independent from the manual batch-and-MERGE path.
5. Record actual outcomes in [`docs/EXPERIMENT_LOG.md`](docs/EXPERIMENT_LOG.md).

For design tradeoffs, see [`docs/DESIGN_DECISIONS.md`](docs/DESIGN_DECISIONS.md).

## Repository structure

```text
notebooks/                  Databricks source notebooks (.py / .sql)
data/                       Synthetic input CSV files
src/labdata/                Local fixture validation and upsert analogue
tests/                      Offline unit tests
docs/                       Architecture, setup and design decisions
resources/                  Illustrative Databricks job fragment
config/                     Example environment configuration
```

## Security and practical limits

- I store **no cloud keys, tokens or subscription IDs** here.
- Creating a storage credential or external location requires administrator permissions; those cells are commented templates.
- I don't recommend running cleanup commands against existing shared environments without approval.
- The examples use small batch data; they aren't throughput, cost or production-reliability benchmarks.
- For a real CDC feed, I would add an authoritative ordering column, change handling, reconciliation and production alerting.

## Learning reference

I used [Ansh Lamba's *Databricks Full Course (With Unity Catalog)*](https://www.youtube.com/watch?v=P5pEeR3xQpI) as the topic roadmap, especially for storage credentials, external locations, volumes, Delta Lake, cloning and Auto Loader. I authored these lab examples and synthetic fixtures independently rather than reproducing the creator's repository. The examples are intended as hands-on study material.
