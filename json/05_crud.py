# CRUD: Create Read Update Delete
from json import load


def fetch_employees():
    with open("./files/employees.json", "r") as f:
        return load(f)


employees = fetch_employees()


def find_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee


print(find_employee(11))


def create_employee(employee_payload):
    new_employee_id = max(employee["id"] for employee in employees) + 1
    new_employee = {"id": new_employee_id, **employee_payload}
    employees.append(new_employee)
    return employees[-1]

    # employees.append({"id": max(i["id"] for i in employees) + 1, **employee_payload})
    # return employees[-1]


print(
    create_employee(
        {
            "first_name": "John",
            "last_name": "Doe",
            "email_address": "john.doe@company.com",
            "gender": "Male",
            "yearly_salary": 120000,
            "years_of_experience": 9,
        },
    )
)


def update_employee(employee_id, employee_payload):
    employee = find_employee(employee_id)
    if employee:
        employee.update(employee_payload)
        return employee


print(update_employee(1000, {"email": "updated@fresh.com"}))


def delete_employee(employee_id):
    employee = find_employee(employee_id)
    if employee:
        employees.remove(employee)
        return employee


print(delete_employee(1))
