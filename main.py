from service import PayrollSystem

def main():
    system = PayrollSystem()

    while True:
        print("\n--- LOGIN MENU ---")
        print("1. Admin Login")
        print("2. Employee Login")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        # 🔐 ADMIN
        if choice == "1":
            if system.admin_login():
                while True:
                    print("\n--- ADMIN MENU ---")
                    print("1. Add Employee")
                    print("2. View Employees")
                    print("3. Update Employee")
                    print("4. Delete Employee")
                    print("5. Generate Payslip")
                    print("6. Logout")

                    admin_choice = input("Enter choice: ").strip()

                    if admin_choice == "1":
                        system.add_employee()
                    elif admin_choice == "2":
                        system.view_employees()
                    elif admin_choice == "3":
                        system.update_employee()
                    elif admin_choice == "4":
                        system.delete_employee()
                    elif admin_choice == "5":
                        system.generate_payslip()
                    elif admin_choice == "6":
                        print("Admin Logged Out Successfully")
                        break
                    else:
                        print("Invalid choice")

        # 👨‍💼 EMPLOYEE
        elif choice == "2":
            emp_id = system.employee_login()

            if emp_id is not None:
                while True:
                    print("\n--- EMPLOYEE MENU ---")
                    print("1. View My Details")
                    print("2. View Payslip")
                    print("3. Logout")

                    emp_choice = input("Enter choice: ").strip()

                    if emp_choice == "1":
                        system.view_my_details(emp_id)
                    elif emp_choice == "2":
                        system.view_my_payslip(emp_id)
                    elif emp_choice == "3":
                        print("Employee Logged Out Successfully")
                        break
                    else:
                        print("Invalid choice")

        elif choice == "3":
            print("Exiting system... Thank you!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()