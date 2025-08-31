import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
from main import main
import os

class TestWithingsIntegration(unittest.TestCase):

    def setUp(self):
        # Create a dummy CSV file for testing
        self.csv_file = 'test_weight.csv'
        data = {
            'Time': ['2025-08-31 07:09:11', '2025-08-31 08:00:00', '2025-08-30 07:11:06'],
            'Family Members': ['sam', 'carla ', 'sam'],
            'WEIGHT (kg)': [80.0, 60.0, 80.5],
            'BODY FAT %': [20.0, 25.0, 20.5]
        }
        df = pd.DataFrame(data)
        df.to_csv(self.csv_file, index=False)

    def tearDown(self):
        # Remove the dummy CSV file
        os.remove(self.csv_file)

    @patch('main.get_fitbit_client')
    @patch('main.log_body_measurements')
    def test_main_flow(self, mock_log_body_measurements, mock_get_fitbit_client):
        # Mock the fitbit client
        mock_client = MagicMock()
        mock_get_fitbit_client.return_value = mock_client

        # Run the main function
        with patch('sys.argv', ['main.py', self.csv_file]):
            main()

        # Check that get_fitbit_client was called for each user
        self.assertEqual(mock_get_fitbit_client.call_count, 2)
        mock_get_fitbit_client.assert_any_call('sam')
        mock_get_fitbit_client.assert_any_call('carla')

        # Check that log_body_measurements was called with the correct data
        self.assertEqual(mock_log_body_measurements.call_count, 3)

        # Note: The order of calls is not guaranteed due to the groupby operation,
        # so we can't assert the calls in a specific order.
        # Instead, we'll check that the calls were made with the expected arguments.

        #Expected calls
        expected_calls = [
            unittest.mock.call(mock_client, pd.Timestamp('2025-08-31 07:09:11'), 80.0, 20.0),
            unittest.mock.call(mock_client, pd.Timestamp('2025-08-30 07:11:06'), 80.5, 20.5),
            unittest.mock.call(mock_client, pd.Timestamp('2025-08-31 08:00:00'), 60.0, 25.0)
        ]

        # Get actual calls
        actual_calls = mock_log_body_measurements.call_args_list

        # Check if all expected calls are in actual calls
        for expected_call in expected_calls:
            self.assertIn(expected_call, actual_calls)

if __name__ == '__main__':
    unittest.main()
