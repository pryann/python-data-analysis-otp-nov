import openpyxl


def read_xlsx_gen(file_path):
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active
    headers = [cell.value for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2, values_only=True):
        yield dict(zip(headers, row))


if __name__ == "__main__":
    gen = read_xlsx_gen("./files/employees-with-header.xlsx")
    for i in gen:
        print(i)
