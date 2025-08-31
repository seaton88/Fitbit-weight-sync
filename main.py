import argparse
import pandas as pd
import fitbit
from dotenv import load_dotenv
import os
from fitbit_client import get_fitbit_client, log_weight
from eufy_data import parse_eufy_csv

def main():
    """
    Main function to parse arguments and run the Eufy to Fitbit import.
    """
    load_dotenv()

    parser = argparse.ArgumentParser(description='Import Eufy weight data into Fitbit.')
    parser.add_argument('csv_file', type=str, help='Path to the Eufy CSV file.')
    args = parser.parse_args()

    print(f"Importing data from {args.csv_file}")

    try:
        fitbit_client = get_fitbit_client()
        print("Successfully authenticated with Fitbit.")
    except ValueError as e:
        print(f"Error: {e}")
        return

    try:
        eufy_data = parse_eufy_csv(args.csv_file)
        print(f"Successfully parsed {len(eufy_data)} records from the CSV file.")
    except ValueError as e:
        print(f"Error: {e}")
        return

    # Iterate through the data and log weights to Fitbit.
    for index, row in eufy_data.iterrows():
        date = row['Date']
        weight = row['Weight(kg)']
        log_weight(fitbit_client, date, weight)

    print("Import complete.")


if __name__ == '__main__':
    main()
