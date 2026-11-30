import csv
from os import path


def validate_columns(file_columns, required_columns):
    missing_columns = [col for col in required_columns if col not in file_columns]

    if missing_columns:
        raise ValueError(f"Missing columns(s): {missing_columns}")

    return [file_columns.index(col) for col in required_columns]


def read_csv(file_path, required_columns):
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        columns = next(reader)
        data_indexes = validate_columns(columns, required_columns)

        for row in reader:
            filtered_row = [row[i] for i in data_indexes]
            yield dict(zip(required_columns, filtered_row))


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    required_columns = ["yearly_salary", "years_of_experience"]
    file_path = path.join("files", "employees-with-header.csv")
    generator = read_csv(file_path, required_columns)

    # for row in generator:
    #     print(row)
    users = [row for row in generator]
    print(users)
