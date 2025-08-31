import fitbit
import os
from dotenv import load_dotenv

def get_fitbit_client(user_name):
    """
    Returns an authorized Fitbit client for the specified user.
    """
    load_dotenv()
    user_prefix = user_name.upper()
    CLIENT_ID = os.getenv(f"{user_prefix}_FITBIT_CLIENT_ID")
    CLIENT_SECRET = os.getenv(f"{user_prefix}_FITBIT_CLIENT_SECRET")
    ACCESS_TOKEN = os.getenv(f"{user_prefix}_FITBIT_ACCESS_TOKEN")
    REFRESH_TOKEN = os.getenv(f"{user_prefix}_FITBIT_REFRESH_TOKEN")

    if not all([CLIENT_ID, CLIENT_SECRET, ACCESS_TOKEN, REFRESH_TOKEN]):
        raise ValueError(f"Fitbit API credentials for {user_name} not found in .env file.")

    def refresh_cb(token):
        update_tokens(token, user_name)

    client = fitbit.Fitbit(
        CLIENT_ID,
        CLIENT_SECRET,
        oauth2=True,
        access_token=ACCESS_TOKEN,
        refresh_token=REFRESH_TOKEN,
        refresh_cb=refresh_cb,
    )
    return client

def update_tokens(token, user_name):
    """
    Callback to update the tokens in the .env file.
    """
    user_prefix = user_name.upper()
    # This is a bit tricky, as we can't easily rewrite the .env file without
    # disturbing other values. For this application, we'll just print them
    # and the user can update the file manually.
    # A more robust solution would use a proper config file management library.
    print(f"New tokens received for {user_name}. Please update your .env file:")
    print(f"{user_prefix}_FITBIT_ACCESS_TOKEN=\"{token['access_token']}\"")
    print(f"{user_prefix}_FITBIT_REFRESH_TOKEN=\"{token['refresh_token']}\"")


def log_body_measurements(client, date, weight, fat=None):
    """
    Logs weight and optionally body fat to Fitbit.

    Args:
        client (fitbit.Fitbit): The authorized Fitbit client.
        date (datetime.datetime): The date and time of the measurement.
        weight (float): The weight in kg.
        fat (float, optional): The body fat percentage. Defaults to None.
    """
    # The Fitbit API expects the date in the format 'YYYY-MM-DD'
    date_str = date.strftime('%Y-%m-%d')
    # The Fitbit API expects the time in the format 'HH:MM:SS'
    time_str = date.strftime('%H:%M:%S')

    data = {'weight': weight, 'time': time_str, 'date': date_str}
    if fat is not None:
        data['fat'] = fat

    try:
        # The log_body method can log both weight and fat.
        response = client.log_body(data)
        log_message = f"Successfully logged weight {weight}kg"
        if fat is not None:
            log_message += f" and body fat {fat}%"
        log_message += f" for {date_str} {time_str}"
        print(log_message)
        return response
    except Exception as e:
        print(f"Error logging body measurements for {date_str}: {e}")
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
