import fitbit
import os
from dotenv import load_dotenv

def get_fitbit_client():
    """
    Returns an authorized Fitbit client.
    """
    load_dotenv()
    CLIENT_ID = os.getenv("FITBIT_CLIENT_ID")
    CLIENT_SECRET = os.getenv("FITBIT_CLIENT_SECRET")
    ACCESS_TOKEN = os.getenv("FITBIT_ACCESS_TOKEN")
    REFRESH_TOKEN = os.getenv("FITBIT_REFRESH_TOKEN")

    if not all([CLIENT_ID, CLIENT_SECRET, ACCESS_TOKEN, REFRESH_TOKEN]):
        raise ValueError("Fitbit API credentials not found in .env file.")

    client = fitbit.Fitbit(
        CLIENT_ID,
        CLIENT_SECRET,
        oauth2=True,
        access_token=ACCESS_TOKEN,
        refresh_token=REFRESH_TOKEN,
        refresh_cb=update_tokens,
    )
    return client

def update_tokens(token):
    """
    Callback to update the tokens in the .env file.
    """
    # This is a bit tricky, as we can't easily rewrite the .env file without
    # disturbing other values. For this application, we'll just print them
    # and the user can update the file manually.
    # A more robust solution would use a proper config file management library.
    print("New tokens received. Please update your .env file:")
    print(f"FITBIT_ACCESS_TOKEN=\"{token['access_token']}\"")
    print(f"FITBIT_REFRESH_TOKEN=\"{token['refresh_token']}\"")


def log_weight(client, date, weight):
    """
    Logs a weight measurement to Fitbit.

    Args:
        client (fitbit.Fitbit): The authorized Fitbit client.
        date (datetime.datetime): The date and time of the measurement.
        weight (float): The weight in kg.
    """
    # The Fitbit API expects the date in the format 'YYYY-MM-DD'
    date_str = date.strftime('%Y-%m-%d')
    # The Fitbit API expects the time in the format 'HH:MM:SS'
    time_str = date.strftime('%H:%M:%S')

    try:
        # The log_body method is used to log weight.
        # It returns a dictionary with the response from the API.
        response = client.log_body(
            date=date_str,
            data={'weight': weight, 'time': time_str}
        )
        print(f"Successfully logged weight {weight}kg for {date_str} {time_str}")
        return response
    except Exception as e:
        print(f"Error logging weight for {date_str}: {e}")
        return None


if __name__ == '__main__':
    # This part of the script is for the initial authorization.
    # It should be run once to get the first set of tokens.
    # The `gather_keys_oauth2` module handles this process.
    # We will instruct the user to run this from the command line.
    print("To get your initial Fitbit API tokens, run the following command:")
    print("python -m fitbit.gather_keys_oauth2")
    print("\nYou will be prompted for your Client ID and Secret.")
    print("After authorization, the script will print your access and refresh tokens.")
    print("Copy these into your .env file.")
