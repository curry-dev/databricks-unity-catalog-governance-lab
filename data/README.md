# Synthetic example data

I use a small fictional retail order dataset so the lab can be explored without real customers, credentials, or cloud data dumps.

- `orders_initial.csv`: initial data for Auto Loader/Delta ingestion labs.
- `orders_incremental.csv`: inserts, updates and a repeated record to illustrate idempotent MERGE.
- `customers.csv`: lookup data for joins and quality assertions.

These are intentionally small. In the cloud, I would upload the CSVs to different paths under a Unity Catalog volume and use checkpoint state for incremental discovery.
