# employee_repository.py
import requests

class EmployeeRepository:
    
    def __init__(self, api_url="http://api.example.com/employees"):
        self.api_url = api_url

    def get_employees(self):
        """
        Fetches employees from the API and returns them sorted by ID.
        """
        try:
            response = requests.get(self.api_url)
            
            # 1. Test successful employee retrieval (status code 200) [cite: 15]
            if response.status_code == 200:
                employees = response.json()
                
                # 2. Sorts the retrieved employees by their IDs 
                if not employees:
                    return [] # Handle empty list
                
                return sorted(employees, key=lambda x: x['id'])
            
            # 3. Test error handling (non-200) [cite: 26]
            else:
                return None # Return None on API error
        
        except requests.exceptions.RequestException:
            return None # Handle network errors
