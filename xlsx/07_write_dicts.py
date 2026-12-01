from os import path
from turtle import shearfactor

import openpyxl


def write_xlsx(file_path, data):
    if not data:
        return
    wb = openpyxl.Workbook()
    sheet = wb.active
    #  ha kell a header info is bel akkor:
    sheet.append(list(data[0].keys()))
    for row in data:
        sheet.append(list(row.values()))
    wb.save(file_path)


if __name__ == "__main__":
    rows = [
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

    filename = path.join("files", "backup-2.xlsx")
    write_xlsx(filename, rows)
