import re


def name_clear(file_name: str) -> list:
    with open(file_name, "r", encoding="utf-8") as file:
        name_list = file.readlines()

    new_list_name = []

    for index in name_list:
        temp_name = ""
        for symbol in re.findall(r"[a-zA-Zа-яА-Я]+", index):
            temp_name += symbol
        if len(temp_name) > 0:
            new_list_name.append(temp_name)

    return new_list_name


def list_russian_name(list_name: list) -> list:
    new_list_name = re.findall(r"[А-Яа-я]+", " ".join(list_name))
    with open("./data/russian_names.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(sorted(new_list_name)))
    return sorted(new_list_name)


def list_english_name(list_name: list) -> list:
    new_list_name = re.findall(r"[A-Za-z]+", " ".join(list_name))
    with open("./data/english_names.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(sorted(new_list_name)))
    return sorted(new_list_name)
