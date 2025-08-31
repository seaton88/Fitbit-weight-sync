import pandas as pd

def parse_withings_csv(csv_file):
    """
    Parses the Withings CSV file and returns a dictionary of DataFrames,
    one for each family member.

    Args:
        csv_file (str): The path to the Withings CSV file.

    Returns:
        dict: A dictionary where keys are family member names and values
              are pandas.DataFrames with their data.
    """
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        raise ValueError(f"Error: The file '{csv_file}' was not found.")

    # Rename columns to be more Python-friendly
    df.rename(columns={
        'Time': 'time',
        'Family Members': 'family_member',
        'WEIGHT (kg)': 'weight',
        'BODY FAT %': 'fat',
    }, inplace=True)

    # Convert the 'time' column to datetime objects
    df['time'] = pd.to_datetime(df['time'])

    # Strip whitespace from family member names
    df['family_member'] = df['family_member'].str.strip()

    # Create a dictionary of DataFrames for each family member
    user_data = {
        name: group for name, group in df.groupby('family_member')
    }

    return user_data
