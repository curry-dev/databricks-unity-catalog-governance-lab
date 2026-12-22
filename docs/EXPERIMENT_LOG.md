# Experiment log template

| Run date | Workspace / compute | Notebook | Expected result | Actual result | Follow-up |
| --- | --- | --- | --- | --- | --- |
| — | Not run | 03_ingest_and_quality | Four order records in managed Delta table | Not verified in Azure | Upload sample data and run |
| — | Not run | 04_merge_updates | Five unique orders, O-1002 marked SHIPPED | Not verified in Azure | Verify MERGE repeatability |
| — | Not run | 07_autoloader | Initial file ingested into append-only bronze table | Not verified in Azure | Test second file with same checkpoint |

I fill this in only after running the notebooks; I don't substitute expected results for actual execution evidence.
