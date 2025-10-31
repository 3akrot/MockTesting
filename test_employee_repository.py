# test_employee_repository.py
import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):

    # Sample data from the assignment [cite: 28]
    MOCK_DATA_UNSORTED = [
        {"id": 3, "name": "Alice", "position": "Developer"}, [cite: 30, 32, 33]
        {"id": 1, "name": "Bob", "position": "Manager"}, [cite: 34, 36, 37]
        {"id": 2, "name": "Charlie", "position": "Designer"} [cite: 38, 42, 43]
    ]
    
    # Expected sorted output [cite: 46]
    EXPECTED_DATA_SORTED = [
        {"id": 1, "name": "Bob", "position": "Manager"}, [cite: 47]
        {"id": 2, "name": "Charlie", "position": "Designer"}, [cite: 48]
        {"id": 3, "name": "Alice", "position": "Developer"} [cite: 49]
    ]

    def setUp(self):
        # Create a new instance for each test
        self.repository = EmployeeRepository(api_url="http://api.example.com/employees")

    @patch('employee_repository.requests.get') # [cite: 55]
    def test_get_employees_success_and_sorted(self, mock_get):
        """
        Tests successful retrieval (200) and verifies the sorting.
        [cite: 15, 17, 23, 24]
        """
        # Arrange: Configure the mock
        mock_response = Mock()
        mock_response.status_code = 200 # [cite: 23]
        mock_response.json.return_value = self.MOCK_DATA_UNSORTED # [cite: 56]
        mock_get.return_value = mock_response
        
        # Act: Call the method under test
        employees = self.repository.get_employees()
        
        # Assert: Check the results
        mock_get.assert_called_once_with("http://api.example.com/employees")
        self.assertEqual(employees, self.EXPECTED_DATA_SORTED)

    @patch('employee_repository.requests.get')
    def test_get_employees_error_handling(self, mock_get):
        """
        Tests error handling for a non-200 response.
        [cite: 26]
        """
        # Arrange: Configure the mock for an error
        mock_response = Mock()
        mock_response.status_code = 500 # Mock a server error [cite: 26]
        mock_get.return_value = mock_response
        
        # Act: Call the method
        employees = self.repository.get_employees()
        
        # Assert: Verify error handling (returns None)
        mock_get.assert_called_once_with("http://api.example.com/employees")
        self.assertIsNone(employees)

    @patch('employee_repository.requests.get')
    def test_get_employees_empty_list(self, mock_get):
        """
        Tests handling of a successful (200) but empty response.
        (This is the 3rd test method to meet requirement [cite: 52])
        """
        # Arrange: Configure the mock
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [] # Return an empty list
        mock_get.return_value = mock_response
        
        # Act: Call the method
        employees = self.repository.get_employees()
        
        # Assert: Check for an empty list
        mock_get.assert_called_once_with("http://api.example.com/employees")
        self.assertEqual(employees, [])

if __name__ == '__main__':
    unittest.main()
