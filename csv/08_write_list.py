import csv


# def write_csv(file_path, rows, header=None):
#     with open(file_path, "w", newline="") as csvfile:
#         csv_write = csv.writer(csvfile)
#         if header:
#             csv_write.writerow(header)
#         csv_write.writerows(rows)


def write_csv(file_path, rows):
    with open(file_path, "w", newline="") as csvfile:
        csv_write = csv.writer(csvfile)
        csv_write.writerows(rows)


if __name__ == "__main__":
    rows = [
        [
            "id",
            "first_name",
            "last_name",
            "email_address",
            "gender",
            "yearly_salary",
            "years_of_experience",
        ],
        [1, "John", "Doe", "john.doe@company.com", "Male", 120000, 9],
        [2, "Jane", "Doe", "jane.doe@company.com", "Female", 90000, 3],
    ]

    file_path = "./files/employees_backup.csv"

    # write_csv(file_path, rows[1:], rows[0])
    write_csv(file_path, rows)
