import openpyxl


def read_xlsx(file_path, skip_first=False):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))
    return rows[skip_first:]


if __name__ == "__main__":
    print(read_xlsx("./files/employees-with-header.xlsx", True))
