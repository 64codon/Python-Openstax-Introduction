class Employee():
    def print_company(self):
        print("Employee works at Stark Industries")

# Define Developer class
class Developer(Employee):
    def update_codebase(self):
        print("Employee has updated the codebase")

python_dev = Developer()
# Call Employee and Developer methods
python_dev.print_company()
python_dev.update_codebase()