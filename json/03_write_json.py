from json import dump


def write_json(file_path, data):
    with open(file_path, "w") as f:
        dump(data, f)


if __name__ == "__main__":
    data = [
        {
            "id": 1,
            "first_name": "John",
            "last_name": "Doe",
            "email_address": "john.doe@company.com",
            "gender": "Male",
            "yearly_salary": 120000,
            "years_of_experience": 9,
        },
        {
            "id": 2,
            "first_name": "Jane",
            "last_name": "Doe",
            "email_address": "jane.doe@company.com",
            "gender": "Female",
            "yearly_salary": 90000,
            "years_of_experience": 3,
        },
    ]

    write_json("./files/employees_backup.json", data)
