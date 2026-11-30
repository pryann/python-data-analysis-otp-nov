import csv

if __name__ == "__main__":
    rows = [
        {
            "id": 3,
            "first_name": "John",
            "last_name": "Doe",
            "email_address": "john.doe@company.com",
            "gender": "Male",
            "yearly_salary": 120000,
            "years_of_experience": 9,
        },
        {
            "id": 4,
            "last_name": "Doe",
            "email_address": "jane.doe@company.com",
            "gender": "Female",
            "yearly_salary": 90000,
            "years_of_experience": 3,
        },
    ]

    file_path = "./files/employees_from_dict.csv"
