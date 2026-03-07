# Datasets

### Datasets collected from R packages
 - mlbench
 - kernlab
 - klaR
 - car
 - reshape2
 - hflights
 - ISLR

### The original source repositories are:
 - ftp://ftp.ics.uci.edu/pub/machine-learning-databases
 - http://www.ics.uci.edu/~mlearn/MLRepository.html
 - http://kdd.ics.uci.edu
 - http://www.liacs.nl/~putten/library/cc2000/ (ticdata)

---

## Connected BigQuery (BQ) Sources

This repository includes metadata for connected BigQuery data sources, organized into the following source groups:

| Source ID | Name | Dataset | Tables |
|-----------|------|---------|--------|
| bq-source-001 | UCI ML Repository - Classification Datasets | `uci_ml_classification` | 8 |
| bq-source-002 | Financial & Economic Datasets | `financial_economic` | 5 |
| bq-source-003 | Retail & E-Commerce Datasets | `retail_ecommerce` | 4 |
| bq-source-004 | Regression & Statistical Datasets | `regression_statistical` | 6 |
| bq-source-005 | Time Series Datasets | `time_series` | 4 |

BQ source metadata is stored in [`bq_sources.json`](./bq_sources.json). Each source entry includes:
- **Project ID** and **Dataset ID** for the BigQuery location
- **Table details**: row count, column count, schema (where available), local file reference, and labels
- **Connection info**: auth method and data location

### Viewing BQ Source Details

Use the [`bq_sources.py`](./bq_sources.py) utility to explore connected sources:

```bash
# List all connected BQ sources
python bq_sources.py --list

# Show full details for all sources
python bq_sources.py

# Show details for a specific source
python bq_sources.py --source bq-source-001

# Find a specific table across all sources
python bq_sources.py --table breast_cancer

# Output as JSON
python bq_sources.py --format json --source bq-source-002
```
