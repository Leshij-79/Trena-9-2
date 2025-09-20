import re

def name_clear(file_name: str) -> str:
    with open(file_name, "r", encoding="utf-8") as file:
        name_list = file.readlines()

    new_list_name = []

    for index in name_list:
        temp_name = index.replace("\n", "")
        sbor_name = ""
        for symbol in re.findall(r"[a-zA-Zа-яА-Я]+", temp_name):
            sbor_name += symbol
        if len(sbor_name) > 0:
            new_list_name.append(sbor_name)

    return new_list_name
