# Design decisions and tradeoffs

## Managed versus external storage

I use a managed Delta table for the core order model because Databricks owns its storage lifecycle and makes table cleanup easier. For raw file drops I prefer an **external volume** backed by ADLS Gen2, so files and their cloud lifecycle can be governed independently from the table metadata.

## Storage security

I use an Azure managed identity through a Databricks Access Connector rather than storing access keys in notebooks. Unity Catalog governs access to the credential, external location, volume, schema and tables. Azure RBAC is also required and is evaluated separately.

## Full load versus MERGE

For the tiny sample I create an initial table and then MERGE a second batch. The MERGE deduplicates **identical rows** and explicitly fails when conflicting records share a business key. For a production CDC feed I would need an authoritative event timestamp or sequence number to determine the winner.

## Auto Loader

I use `availableNow=True` to process files currently present and stop, which suits a scheduled ingestion job. The checkpoint tracks progress and schema is explicit. I don't treat an append-only raw stream as a clean, current-state model.

## Delta maintenance

History and time travel make it possible to inspect earlier snapshots; old versions depend on retaining the underlying data files. I use OPTIMIZE separately and leave VACUUM as an intentional maintenance operation, not part of the default lab.

## Cloning

I compare deep and shallow cloning in a scratch schema. I do not rely on a shallow clone as an independent copy of the data files.

## Scope and limitations

This repository contains implementation examples, **not evidence that an Azure workspace, UC permissions or a production workflow have been deployed**. I validated the included local fixtures and unit tests. Cloud notebook operations remain to be executed and confirmed in a permitted workspace. The example `job.example.yml` is a reference fragment; it is not a deployable bundle until integrated into a valid bundle definition.
