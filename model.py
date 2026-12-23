class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        bonus = 0.10 * self.basic_salary
        deduction = 0.05 * self.basic_salary
        net_salary = self.basic_salary + bonus - deduction
        return bonus, deduction, net_salary

    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "basic_salary": self.basic_salary
        }

    @staticmethod
    def from_dict(data):
        return Employee(
            data["emp_id"],
            data["name"],
            data["basic_salary"]
        )