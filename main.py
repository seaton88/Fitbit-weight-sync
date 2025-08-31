import argparse
import pandas as pd
from dotenv import load_dotenv
from fitbit_client import get_fitbit_client, log_body_measurements
from withings_data import parse_withings_csv

def main():
    """
    Main function to parse arguments and run the Withings to Fitbit import.
    """
    load_dotenv()

    parser = argparse.ArgumentParser(description='Import Withings weight data into Fitbit.')
    parser.add_argument('csv_file', type=str, help='Path to the Withings CSV file.')
    args = parser.parse_args()

    print(f"Importing data from {args.csv_file}")

    try:
        user_data = parse_withings_csv(args.csv_file)
        print(f"Successfully parsed data for {len(user_data)} users.")
    except ValueError as e:
        print(f"Error: {e}")
        return

    for user_name, data in user_data.items():
        print(f"\nProcessing data for {user_name}...")
        try:
            fitbit_client = get_fitbit_client(user_name)
            print(f"Successfully authenticated with Fitbit for {user_name}.")
        except ValueError as e:
            print(f"Error: {e}")
            continue

        # Iterate through the data and log measurements to Fitbit.
        for index, row in data.iterrows():
            date = row['time']
            weight = row['weight']
            fat = row['fat'] if 'fat' in row and pd.notna(row['fat']) else None
            log_body_measurements(fitbit_client, date, weight, fat)

    print("\nImport complete.")


if __name__ == '__main__':
    main()
