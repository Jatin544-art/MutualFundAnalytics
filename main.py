"""
Main orchestration script for the Mutual Fund Analytics project.
"""

import sys
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Add project root to python path to import scripts
project_root = Path(__file__).resolve().parent
sys.path.append(str(project_root))

from scripts.live_nav_fetch import fetch_nav_data, SCHEMES_TO_TRACK
from scripts.data_ingestion import ingest_and_summarize

def main():
    print("Starting Mutual Fund ETL Pipeline...")
    logger.info("Starting Mutual Fund ETL Pipeline")
    
    raw_data_dir = project_root / "data" / "raw"
    reports_dir = project_root / "reports"
    
    try:
        print("\n--- Step 1: Fetching Live NAV Data ---")
        fetch_nav_data(SCHEMES_TO_TRACK, raw_data_dir)
        print("Success: Live NAV data fetched.\n")
        
        print("--- Step 2: Data Ingestion and Quality Check ---")
        ingest_and_summarize(raw_data_dir, reports_dir)
        print("Success: Data ingestion completed and report generated.\n")
        
        print("Mutual Fund ETL Pipeline completed successfully!")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        print(f"Failure: Pipeline failed due to an error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
