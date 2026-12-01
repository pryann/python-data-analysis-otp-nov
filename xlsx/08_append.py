from os import path

import openpyxl


def generate_id(sheet, id_index):
    ids = [row[id_index] for row in sheet.iter_rows(min_row=2, values_only=True)]
    return max(ids, default=0) + 1


def append_xlsx(file_path, data):
    if not data:
        return
    if not path.exists(file_path):
        raise FileExistsError("File not found")
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active
    headers = ["id", *data[0]]
    new_id = generate_id(sheet, headers.index("id"))

    for id, row in enumerate(data, start=new_id):
        record = {"id": id, **row}
        sheet.append([record.get(col) for col in headers])

    wb.save(file_path)


if __name__ == "__main__":
    rows = [
        {
            "first_name": "John",
            "last_name": "Doe",
            "email_address": "john.doe@company.com",
            "gender": "Male",
            "yearly_salary": 120000,
            "years_of_experience": 9,
        },
        {
            "first_name": "Jane",
            "last_name": "Doe",
            "email_address": "jane.doe@company.com",
            "gender": "Female",
            "yearly_salary": 90000,
            "years_of_experience": 3,
        },
    ]

    filename = path.join("files", "employees-with-header.xlsx")
    append_xlsx(filename, rows)
