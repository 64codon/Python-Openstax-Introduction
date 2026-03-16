employees = {
    1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
    1002: {"name": "Bob", "department": "Sales", "salary": 50000},
    1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
    1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
    1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}

# Create and populate dept_employees dictionary
dept_employees = {}

for employee_id, employee_info in employees.items():

  if employee_info["department"] not in dept_employees:
    dept_employees[employee_info["department"]] = {}
  
  dept = employee_info["department"]
  del employee_info["department"]
  # If it's e.g. "Engineering"
  # Save that string so that we can use it to access the nested dictionaries in dept_employees
  # Delete "Engineering" from the nested dictionary we are on in the main dictionary within employees
  
  dept_employees[dept][employee_id] = employee_info

# Print the content of the dictionary after the population
print(dept_employees)