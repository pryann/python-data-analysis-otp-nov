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


def generate_stat(data, column_name):
    stat = {
        "min": None,
        "max": None,
        "sum": None,
        "avg": None,
        "count": 0,
    }
    # in  a real app check the conversion, use error handling
    values = [float(item[column_name]) for item in data]
    if values:
        #  you can crete stat here, do not need to crete the top of the function
        stat["min"] = min(values)
        stat["max"] = max(values)
        stat["sum"] = sum(values)
        stat["count"] = len(values)
        stat["avg"] = stat["sum"] / stat["count"]

    return stat


if __name__ == "__main__":
    # read_csv("./files/employees-with-header.csv")
    required_columns = ["yearly_salary", "years_of_experience"]
    file_path = path.join("files", "employees-with-header.csv")
    generator = read_csv(file_path, required_columns)

    # for row in generator:
    #     print(row)
    users = [row for row in generator]
    print(generate_stat(users, "years_of_experience"))
