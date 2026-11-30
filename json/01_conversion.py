from json import dumps, loads


employee_json = """{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "email_address": "john.doe@company.com",
  "gender": "Male",
  "yearly_salary": 120000,
  "years_of_experience": 9
}"""


print(type(employee_json))

employee = loads(employee_json)
print(type(employee))
employee["first_name"] = "Jane"
print(employee)

updated_employee = dumps(employee)
print(type(updated_employee), updated_employee)
