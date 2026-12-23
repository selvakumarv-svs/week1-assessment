"""Task 1: Python core, OOP, inheritance and exceptions."""

def bonus(salary, rate=0.1, *extras, **options):
    """Return percentage bonus plus extra amounts, optionally limited by cap."""
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result


class InvalidSalaryError(Exception):
    """Raised when an employee salary is negative."""


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Monthly salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (f"Manager: {self.name}, Monthly salary: {self.salary}, "
                f"Team size: {self.team_size}")


def main():
    employees = [
        {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
        {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
        {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
        {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
        {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
        {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
        {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
        {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"},
    ]

    print("Bonus:", bonus(50000, 0.1, 1000, 500, cap=6000))
    emp = Employee("Arun", 30000)
    mgr = Manager("Divya", 75000, 5)
    print(emp.get_details(), "| Annual:", emp.annual_salary())
    print(mgr.get_details(), "| Annual:", mgr.annual_salary())

    try:
        Employee("Test", -500)
    except InvalidSalaryError as error:
        print("Error:", error)
    finally:
        print("Transaction finished")

    above_50000 = [e["name"] for e in employees if e["salary"] > 50000]
    raised_salaries = list(map(lambda e: round(e["salary"] * 1.10, 2), employees))
    chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
    print("Above 50000:", above_50000)
    print("10% raised salaries:", raised_salaries)
    print("Chennai:", [e["name"] for e in chennai])

    print("Loop salaries:")
    for salary in [30000, 0, 45000, 90000, 52000]:
        if salary == 0:
            continue
        if salary > 85000:
            print("Stopped at:", salary)
            break
        print(salary)


if __name__ == "__main__":
    main()
