# Eufy to Fitbit Weight Importer

This application takes a CSV file of historical weight data from Eufy and writes it to a Fitbit account.

## Setup

### 1. Export your data from the EufyLife app.

You can export your data from the EufyLife app by going to your user profile, selecting "Export Data", and choosing the date range you want to export. The app will generate a CSV file.

### 2. Set up your Fitbit API credentials.

To use this application, you need to register a new application with Fitbit and get a client ID and secret.

1. Go to [https://dev.fitbit.com/](https://dev.fitbit.com/) and log in with your Fitbit account.
2. Click on "Manage" and then "Register An App".
3. Fill out the form:
   - **Application Name:** Choose a name, e.g., "Eufy to Fitbit Importer".
   - **Description:** A brief description of the app.
   - **Application Website:** You can use a placeholder, e.g., `http://localhost`.
   - **Organization:** Your name or company.
   - **Organization Website:** You can use a placeholder.
   - **OAuth 2.0 Application Type:** `Personal`.
   - **Callback URL:** `http://localhost:8080`.
   - **Default Access Type:** `Read & Write`.
4. Agree to the terms of service and click "Register".
5. You will now see your "OAuth 2.0 Client ID" and "Client Secret".
6. Create a `.env` file in the root of this project (you can copy `.env.example`).
7. Copy your Client ID and Secret into the `.env` file.

### 3. Authorize the application.

Now you need to get your initial access and refresh tokens.

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the authorization script:
   ```bash
   python -m fitbit.gather_keys_oauth2
   ```
3. You will be prompted for your Client ID and Secret. Paste them in.
4. The script will open a browser window and ask you to log in to Fitbit and grant access.
5. After you grant access, you will be redirected to the callback URL you set up (`http://localhost:8080`). The page may not load, but that's okay. Copy the entire URL from your browser's address bar.
6. Paste the URL back into the terminal where the script is running.
7. The script will then print your access and refresh tokens.
8. Copy the `access_token` and `refresh_token` into your `.env` file.

## Usage

Once you have completed the setup, you can run the application:

```bash
python main.py your_eufy_data.csv
```
