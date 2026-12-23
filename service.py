import csv
from model import Employee

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

class PayrollSystem:
    def __init__(self):
        self.employees = {}
        self.load_data()

    # 🔐 ADMIN LOGIN
    def admin_login(self):
        username = input("Enter Admin Username: ").strip()
        password = input("Enter Password: ").strip()

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("Admin Login Successful ✅")
            return True
        else:
            print("Invalid Credentials")
            return False

    # 👨‍💼 EMPLOYEE LOGIN
    def employee_login(self):
        emp_id = input("Enter Employee ID: ").strip()

        if emp_id in self.employees:
            print("Employee Login Successful")
            return emp_id
        else:
            print("Employee not found")
            return None

    # ➕ ADD EMPLOYEE
    def add_employee(self):
        try:
            emp_id = input("Enter ID: ").strip()

            if emp_id in self.employees:
                print("Employee already exists!")
                return

            name = input("Enter Name: ").strip()
            salary = float(input("Enter Basic Salary: "))

            if not name:
                print("Name cannot be empty")
                return

            if salary <= 0:
                raise ValueError("Salary must be positive")

            emp = Employee(emp_id, name, salary)
            self.employees[emp_id] = emp.to_dict()

            self.save_data()
            print("Employee Added Successfully ✅")

        except ValueError as e:
            print("Invalid Input:", e)

    # 📄 VIEW EMPLOYEES
    def view_employees(self):
        if not self.employees:
            print("No records found")
            return

        print("\n--- Employee List ---")
        for emp in self.employees.values():
            print(f"ID: {emp['emp_id']}, Name: {emp['name']}, Salary: {emp['basic_salary']}")

    # ✏️ UPDATE EMPLOYEE
    def update_employee(self):
        try:
            emp_id = input("Enter ID to update: ").strip()

            if emp_id not in self.employees:
                print("Employee not found")
                return

            salary = float(input("Enter new salary: "))

            if salary <= 0:
                raise ValueError("Salary must be positive")

            self.employees[emp_id]["basic_salary"] = salary

            self.save_data()
            print("Updated Successfully ✅")

        except ValueError as e:
            print("Invalid input:", e)

    # ❌ DELETE EMPLOYEE
    def delete_employee(self):
        emp_id = input("Enter ID to delete: ").strip()

        if emp_id in self.employees:
            del self.employees[emp_id]
            self.save_data()
            print("Deleted Successfully")
        else:
            print("Employee not found")

    # 🧾 GENERATE PAYSLIP (ADMIN)
    def generate_payslip(self):
        emp_id = input("Enter ID: ").strip()

        if emp_id not in self.employees:
            print("Employee not found")
            return

        emp = Employee.from_dict(self.employees[emp_id])
        bonus, deduction, net = emp.calculate_salary()

        print("\n--- PAYSLIP ---")
        print(f"Name: {emp.name}")
        print(f"Basic Salary: {emp.basic_salary}")
        print(f"Bonus: {bonus}")
        print(f"Deduction: {deduction}")
        print(f"Net Salary: {net}")

    # 👨‍💼 EMPLOYEE FEATURES
    def view_my_details(self, emp_id):
        emp = self.employees[emp_id]
        print(f"\nID: {emp['emp_id']}, Name: {emp['name']}, Salary: {emp['basic_salary']}")

    def view_my_payslip(self, emp_id):
        emp = Employee.from_dict(self.employees[emp_id])
        bonus, deduction, net = emp.calculate_salary()

        print("\n--- MY PAYSLIP ---")
        print(f"Name: {emp.name}")
        print(f"Basic Salary: {emp.basic_salary}")
        print(f"Bonus: {bonus}")
        print(f"Deduction: {deduction}")
        print(f"Net Salary: {net}")

    # 💾 SAVE DATA (CSV)
    def save_data(self):
        with open("data.csv", "w", newline="") as file:
            writer = csv.writer(file) # write data into the file row by row

            # Header
            writer.writerow(["emp_id", "name", "basic_salary"])

            # Write all employees
            for emp_id, emp in self.employees.items():
                writer.writerow([emp_id, emp["name"], emp["basic_salary"]])

    # 📂 LOAD DATA (CSV)  
    
    def load_data(self):
        try:
            self.employees = {}   # ✅ reset before loading

            with open("data.csv", "r") as file:
                reader = csv.DictReader(file) #  {"emp_id": "101", "name": "Amit", "basic_salary": "50000"}

                for row in reader:
                    if row["emp_id"]:   # ✅ avoid empty rows
                        self.employees[row["emp_id"]] = { # store data in format - "101": { ... }
                            "emp_id": row["emp_id"],
                            "name": row["name"],
                            "basic_salary": float(row["basic_salary"])
                        }

        except FileNotFoundError:
            self.employees = {}