class Employee():
    count = 0    
    def __init__(self):
        Employee.count += 1
        self.e_id = Employee.count
        self.hire_year = 2023

    def print_info(self):
        print("Employee", self.e_id, "was hired in", self.hire_year)

# Define Developer class
class Developer(Employee):
    def __init__(self, lang_xp):
        super().__init__()

        self.lang_xp = lang_xp

    def print_info(self):
        super().print_info()
        print(f"Language(s): {self.lang_xp}")

python_dev = Developer(["Python", "C++", "Java"])
python_dev.print_info()