import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
from main import main
from eufy_data import parse_eufy_csv
import os

class TestEufyToFitbit(unittest.TestCase):

    def setUp(self):
        # Create a sample CSV file for testing
        self.csv_file = 'test_eufy_data.csv'
        data = {'Date': ['2023-01-01 08:00:00', '2023-01-02 08:05:00'],
                'Weight(kg)': [80.5, 80.2]}
        df = pd.DataFrame(data)
        df.to_csv(self.csv_file, index=False)

    def tearDown(self):
        # Remove the sample CSV file
        os.remove(self.csv_file)

    def test_parse_eufy_csv(self):
        # Test the CSV parsing function
        df = parse_eufy_csv(self.csv_file)
        self.assertEqual(len(df), 2)
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(df['Date']))

    @patch('main.get_fitbit_client')
    @patch('main.log_weight')
    def test_main_flow(self, mock_log_weight, mock_get_fitbit_client):
        # Mock the Fitbit client and log_weight function
        mock_client = MagicMock()
        mock_get_fitbit_client.return_value = mock_client

        # Run the main function with the test CSV
        with patch('sys.argv', ['main.py', self.csv_file]):
            main()

        # Check that get_fitbit_client was called
        mock_get_fitbit_client.assert_called_once()

        # Check that log_weight was called for each row in the CSV
        self.assertEqual(mock_log_weight.call_count, 2)


if __name__ == '__main__':
    unittest.main()
