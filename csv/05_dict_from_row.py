import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        columns = next(reader)

        for row in reader:
            yield dict(zip(columns, row))


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    file_path = path.join("files", "employees-with-header.csv")
    generator = read_csv(file_path)

    for row in generator:
        print(row)
