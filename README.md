# MutualFundAnalytics

## Project Overview
MutualFundAnalytics is a Python-based ETL pipeline designed to fetch live Net Asset Value (NAV) data for specific mutual fund schemes, process the raw data, and generate comprehensive data quality reports.

## Folder Structure
- `data/`: Contains raw downloaded data and processed datasets.
- `dashboard/`: Directory for visualization dashboards.
- `notebooks/`: Jupyter notebooks for exploratory data analysis.
- `reports/`: Markdown reports summarizing data quality and pipeline runs.
- `scripts/`: Python modules for ETL tasks (data fetching, ingestion).
- `sql/`: SQL scripts for database operations.

## Installation
Ensure you have Python installed on your system.

### Virtual Environment Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On Linux/Mac: `source venv/bin/activate`

### Dependencies
Install the required packages using pip:
```bash
python -m pip install -r requirements.txt
```

## Running Instructions
To execute the complete ETL pipeline, run the main orchestrator script:
```bash
python main.py
```

## Expected Outputs
1. **Raw CSV Files**: Downloaded mutual fund NAV data will be saved inside `data/raw/` with filenames corresponding to their scheme codes (e.g., `125497.csv`).
2. **Data Quality Report**: A markdown report named `data_quality_summary.md` will be generated inside the `reports/` directory, detailing the shape, data types, missing values, and duplicate counts of each dataset.
3. **Console Output**: Live progress and file statistics will be printed to the terminal during execution.
