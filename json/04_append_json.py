from json import dump, load


def read_json(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return load(f)


def write_json(file_path, data):
    with open(file_path, "w", encoding="UTF-8") as f:
        dump(data, f)


if __name__ == "__main__":
    data = {
        "id": 3,
        "first_name": "John",
        "last_name": "Doe",
        "email_address": "john.doe@company.com",
        "gender": "Male",
        "yearly_salary": 120000,
        "years_of_experience": 9,
    }
    file_path = "./files/employees_backup.json"
    content = read_json(file_path)
    content.append(data)
    print(content)
    write_json(file_path, content)
