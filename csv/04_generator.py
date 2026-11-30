import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as file:
        yield from csv.reader(file)


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    file_path = path.join("files", "employees-with-header.csv")
    generator = read_csv(file_path)

    # print(next(generator))
    # print(next(generator))
    # print(next(generator))

    for row in generator:
        print(row)
