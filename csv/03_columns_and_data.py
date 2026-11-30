import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        content = [row for row in reader]
        return content[0], content[1:]


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    file_path = path.join("files", "employees-with-header.csv")
    columns, data = read_csv(file_path)
    print(columns)
    print(data)
