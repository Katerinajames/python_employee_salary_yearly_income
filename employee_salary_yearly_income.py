
class Employee:
    def __init__(self, first, last, monthly_salary):
        self.first = first
        self.last = last
        if 400 <= monthly_salary <= 500:
            self.monthly_salary = monthly_salary
        else:
            raise ValueError("Monthly salary must be between 400 and 500 euros")

    def yearly_salary(self):
        return self.monthly_salary * 12

print("----------------------------------")

e = Employee("Kat", "Papa", 401)
print("Our employee is", e.first, e.last)
print("Our employee's monthly salary is", e.monthly_salary, "euros")
print("Our employee's yearly income is", e.yearly_salary(), "euros")
