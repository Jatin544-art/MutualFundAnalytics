"""
Module to fetch live NAV data from mfapi.in and save it as CSV files.
"""

import logging
import requests
import pandas as pd
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

SCHEMES_TO_TRACK = [
    125497,
    119551,
    120503,
    118632,
    119092,
    120841
]

def fetch_nav_data(scheme_codes: list[int], output_dir: Path) -> None:
    """
    Fetches NAV data for given scheme codes and saves them as CSV files.
    
    Args:
        scheme_codes (list[int]): List of mutual fund scheme codes.
        output_dir (Path): Directory to save the downloaded CSV files.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    
    for scheme_code in scheme_codes:
        url = f"https://api.mfapi.in/mf/{scheme_code}"
        logger.info(f"Fetching data for scheme: {scheme_code} from {url}")
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if "data" not in data or not data["data"]:
                logger.warning(f"No data found for scheme {scheme_code}")
                continue
            
            df = pd.DataFrame(data["data"])
            
            # Save to CSV
            output_file = output_dir / f"{scheme_code}.csv"
            df.to_csv(output_file, index=False)
            logger.info(f"Successfully saved {scheme_code}.csv to {output_file}")
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch data for scheme {scheme_code}. Error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error for scheme {scheme_code}: {e}")

if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    fetch_nav_data(SCHEMES_TO_TRACK, raw_dir)
