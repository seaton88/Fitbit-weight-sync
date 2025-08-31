import pandas as pd

def parse_eufy_csv(csv_file):
    """
    Parses the Eufy CSV file and returns a DataFrame.

    Args:
        csv_file (str): The path to the Eufy CSV file.

    Returns:
        pandas.DataFrame: A DataFrame with the parsed data.
    """
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        raise ValueError(f"Error: The file '{csv_file}' was not found.")

    # Eufy CSV has columns 'Date' and 'Weight(kg)'
    # We need to make sure these columns exist.
    required_columns = ['Date', 'Weight(kg)']
    if not all(col in df.columns for col in required_columns):
        raise ValueError("Error: The CSV file does not have the required columns: 'Date' and 'Weight(kg)'.")

    # Convert the 'Date' column to datetime objects
    df['Date'] = pd.to_datetime(df['Date'])

    return df
