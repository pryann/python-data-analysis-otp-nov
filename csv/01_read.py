import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        return [row for row in reader]


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    file_path = path.join("files", "employees-with-header.csv")
    print(read_csv(file_path))
