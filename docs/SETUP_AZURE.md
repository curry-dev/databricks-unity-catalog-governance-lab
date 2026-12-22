# Azure & Unity Catalog setup

I keep this setup explicit because permissions and storage ownership are part of the lab—not assumptions hidden in notebooks.

## Azure resources

1. Create or choose an ADLS Gen2 account with hierarchical namespace enabled.
2. Create a `lab` container. Use isolated paths `uc-lab/landing`, `uc-lab/external-tables`, and optionally `uc-lab/managed`.
3. Create an **Azure Databricks Access Connector** with a system-assigned managed identity.
4. Grant the identity the least privileged *appropriate data-plane* Azure RBAC role on the container, e.g. Storage Blob Data Contributor for write demonstrations. A control-plane Owner assignment alone does not grant data access.
5. Create or use a Unity Catalog-enabled Databricks workspace and compatible compute.

## In Unity Catalog

1. A privileged administrator registers a storage credential backed by the Access Connector identity.
2. Create an external location for `abfss://lab@<account>.dfs.core.windows.net/uc-lab/`.
3. Create the managed catalog and schema (or use a catalog already assigned to the workspace).
4. Register an external volume `uc_lab.demo.landing` on the external location's `landing/` subdirectory.
5. Give the lab runner `USE CATALOG`, `USE SCHEMA`, `CREATE TABLE` (when required), and `READ VOLUME` / `WRITE VOLUME` only for appropriate tasks.
6. Upload `data/orders_initial.csv` and `data/orders_incremental.csv` to `/Volumes/uc_lab/demo/landing/orders/`; upload `orders_initial.csv` to `/Volumes/uc_lab/demo/landing/stream_orders/` for the separate Auto Loader demonstration.

> Databricks workspaces with automatic metastore assignment may not require creating a fresh metastore. I verify the existing workspace's metastore rather than creating another.

## Run order

- `00_environment.py` verifies names and paths.
- `01_managed_tables.sql` sets up managed tables and a view (requires SQL notebook import or SQL editor).
- `02_external_storage.sql` is **admin-reference only**; customize commented SQL before running.
- `03_ingest_and_quality.py` creates an initial managed orders table.
- `04_merge_updates.py` applies synthetic incremental changes with idempotent MERGE.
- `05_delta_operations.sql` inspects history and runs OPTIMIZE after ingestion.
- `06_clone_and_views.sql` makes clones in a scratch schema and creates a serving view.
- `07_autoloader.py` runs separately into an append-only bronze table with a persistent checkpoint.
- `08_access_checks.sql` inspects catalog grants; any write-side permission changes are examples only.

## Key principles

- I avoid hardcoded secrets, SAS tokens and storage account keys.
- I keep checkpoints outside the incoming file directory.
- I don't use `VACUUM` automatically: retention should be coordinated with time travel and downstream readers.
- Repeated Auto Loader runs discover newly arrived files; they do not automatically MERGE or update existing records.
- Notebook paths, catalog names and Azure identifiers here are examples, not proof of a live deployment.
