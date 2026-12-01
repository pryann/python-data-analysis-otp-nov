import openpyxl


def read_xlsx_gen(file_path):
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active
    # headers = [cell.value for cell in sheet[1]]
    # yield headers
    # yield from sheet.iter_rows(min_row=2, values_only=True)
    yield from sheet.iter_rows(values_only=True)


if __name__ == "__main__":
    gen = read_xlsx_gen("./files/employees-with-header.xlsx")
    print(next(gen))
    for i in gen:
        print(i)
