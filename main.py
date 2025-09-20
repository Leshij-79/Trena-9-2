from src.module import name_clear, list_russian_name, list_english_name

list_name = name_clear("./data/names.txt")
print(list_name)
list_rus_name = list_russian_name(list_name)
print(list_rus_name)
list_eng_name = list_english_name(list_name)
print(list_eng_name)
