import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
from main import main
import os

class TestEufyToFitbit(unittest.TestCase):

    def setUp(self):
        # Create a sample CSV file for testing
        self.csv_file = 'test_eufy_data.csv'
        data = {'Date': ['2023-01-01 08:00:00', '2023-01-02 08:05:00'],
                'family_member': ['eufy_user', 'eufy_user'],
                'weight': [80.5, 80.2],
                'fat': [20.1, 20.0]}
        df = pd.DataFrame(data)
        df.to_csv(self.csv_file, index=False)

    def tearDown(self):
        # Remove the sample CSV file
        os.remove(self.csv_file)

    @patch('main.get_fitbit_client')
    @patch('main.log_body_measurements')
    @patch('main.parse_withings_csv')
    def test_main_flow_eufy(self, mock_parse_withings_csv, mock_log_body_measurements, mock_get_fitbit_client):
        # Mock the Fitbit client and log_body_measurements function
        mock_client = MagicMock()
        mock_get_fitbit_client.return_value = mock_client

        # Create a dummy dataframe to be returned by the mocked parser
        eufy_df = pd.read_csv(self.csv_file)
        eufy_df['time'] = pd.to_datetime(eufy_df['Date'])
        mock_parse_withings_csv.return_value = {'eufy_user': eufy_df}


        # Run the main function with the test CSV
        with patch('sys.argv', ['main.py', self.csv_file]):
            main()

        # Check that get_fitbit_client was called
        mock_get_fitbit_client.assert_called_once_with('eufy_user')

        # Check that log_body_measurements was called for each row in the CSV
        self.assertEqual(mock_log_body_measurements.call_count, 2)


if __name__ == '__main__':
    unittest.main()
