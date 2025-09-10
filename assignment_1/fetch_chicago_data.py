import requests
import pandas as pd
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

URL = "https://data.cityofchicago.org/resource/ijzp-q8t2.json"  # Example: crime data

def main():
    logging.info("Fetching data from Chicago Data Portal...")
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching data: {e}")
        return

    logging.info(f"Fetched {len(data)} records")

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Example metric: count unique primary crime types
    metric = df["primary_type"].nunique() if "primary_type" in df else "N/A"

    # Write summary
    with open("chicago_data_summary.txt", "w") as f:
        f.write(f"Total entries: {len(df)}\n")
        f.write(f"Unique crime types: {metric}\n")

    logging.info("Summary written to chicago_data_summary.txt")

if __name__ == "__main__":
    main()

