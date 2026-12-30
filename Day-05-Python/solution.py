class EmployeeManagement:

    def __init__(self):
        self.employees = {}

    def add_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))

            if emp_id in self.employees:
                print("Employee ID already exists.")
                return

            name = input("Enter Employee Name: ").strip()

            if not name:
                print("Name cannot be empty.")
                return

            salary = float(input("Enter Salary: "))

            if salary <= 0:
                print("Salary must be greater than zero.")
                return

            self.employees[emp_id] = {
                "name": name,
                "salary": salary
            }

            print("Employee added successfully.")

        except ValueError:
            print("Please enter valid details.")

    def view_employees(self):
        if not self.employees:
            print("No employee records found.")
            return

        for emp_id, details in self.employees.items():
            print(
                f"ID: {emp_id}, "
                f"Name: {details['name']}, "
                f"Salary: {details['salary']}"
            )

    def search_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))

            employee = self.employees.get(emp_id)

            if employee:
                print("Name:", employee["name"])
                print("Salary:", employee["salary"])
            else:
                print("Employee not found.")

        except ValueError:
            print("Invalid Employee ID.")

    def update_salary(self):
        try:
            emp_id = int(input("Enter Employee ID: "))

            if emp_id not in self.employees:
                print("Employee not found.")
                return

            salary = float(input("Enter New Salary: "))

            if salary <= 0:
                print("Salary must be greater than zero.")
                return

            self.employees[emp_id]["salary"] = salary
            print("Salary updated successfully.")

        except ValueError:
            print("Please enter valid details.")

    def delete_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))

            if emp_id in self.employees:
                del self.employees[emp_id]
                print("Employee deleted successfully.")
            else:
                print("Employee not found.")

        except ValueError:
            print("Invalid Employee ID.")


def main():

    system = EmployeeManagement()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            system.add_employee()

        elif choice == "2":
            system.view_employees()

        elif choice == "3":
            system.search_employee()

        elif choice == "4":
            system.update_salary()

        elif choice == "5":
            system.delete_employee()

        elif choice == "6":
            print("Program closed.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
