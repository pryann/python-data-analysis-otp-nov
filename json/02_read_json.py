from json import load


def fetch_items(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return load(f)


if __name__ == "__main__":
    result = fetch_items("./files/employees.json")
    print(type(result), result)
