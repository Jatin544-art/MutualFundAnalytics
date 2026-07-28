"""
Module to ingest CSV files and generate data quality summaries.
"""

import logging
import pandas as pd
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def ingest_and_summarize(input_dir: Path, report_dir: Path) -> None:
    """
    Reads all CSV files in input_dir, prints their summaries, and writes 
    a markdown report to report_dir.
    
    Args:
        input_dir (Path): Directory containing raw CSV files.
        report_dir (Path): Directory to save the summary report.
    """
    report_dir.mkdir(parents=True, exist_ok=True)
    report_file = report_dir / "data_quality_summary.md"
    
    report_lines = [
        "# Data Quality Summary\n",
        "This report summarizes the data quality of the downloaded mutual fund NAV datasets.\n"
    ]
    
    csv_files = list(input_dir.glob("*.csv"))
    
    if not csv_files:
        logger.warning(f"No CSV files found in {input_dir}")
        report_lines.append("**No data files found to summarize.**\n")
    else:
        logger.info(f"Found {len(csv_files)} CSV files in {input_dir}")
    
    for file_path in csv_files:
        logger.info(f"Processing file: {file_path.name}")
        try:
            df = pd.read_csv(file_path)
            
            # Extract statistics
            shape = df.shape
            columns = df.columns.tolist()
            dtypes = df.dtypes.to_dict()
            missing_values = df.isnull().sum().to_dict()
            duplicate_count = df.duplicated().sum()
            head_df = df.head()
            
            # Print to console
            print("-" * 50)
            print(f"File Name: {file_path.name}")
            print(f"Shape: {shape}")
            print(f"Columns: {columns}")
            print(f"Data Types:\n{df.dtypes}")
            print(f"First 5 rows:\n{head_df}")
            print(f"Missing Values:\n{df.isnull().sum()}")
            print(f"Duplicate Count: {duplicate_count}")
            print("-" * 50)
            
            # Append to markdown report
            report_lines.append(f"## File: {file_path.name}\n")
            report_lines.append(f"- **Shape**: {shape[0]} rows, {shape[1]} columns\n")
            report_lines.append(f"- **Columns**: {', '.join(columns)}\n")
            report_lines.append(f"- **Duplicate Count**: {duplicate_count}\n")
            
            report_lines.append("### Missing Values\n")
            for col, missing in missing_values.items():
                report_lines.append(f"- {col}: {missing}\n")
                
            report_lines.append("### Data Types\n")
            for col, dtype in dtypes.items():
                report_lines.append(f"- {col}: {dtype}\n")
            report_lines.append("\n---\n")
            
        except Exception as e:
            logger.error(f"Failed to process {file_path.name}. Error: {e}")
            report_lines.append(f"## File: {file_path.name}\n")
            report_lines.append(f"**Error processing file:** {e}\n\n---\n")
            
    try:
        with open(report_file, "w") as f:
            f.writelines(report_lines)
        logger.info(f"Data quality summary saved to {report_file}")
    except Exception as e:
        logger.error(f"Failed to write report to {report_file}. Error: {e}")

if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    reports_dir = project_root / "reports"
    ingest_and_summarize(raw_dir, reports_dir)
