def write_and_read(text: str, filename: str):
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(text + '\n')  # пишет текст и перенос на новую строку
    with open(filename, 'r', encoding='utf-8') as f:# Открываем файл чтаем
        lines = f.readlines()  # Получаем список всех строк файла
    print(f"Содержимое файла {filename} (четные строки):")
    for index, line in enumerate(lines):
        if index % 2 != 0:
            print(f"Строка {index + 1}: {line.strip()}")
write_and_read("Привет, это новая строка!", "my_file.txt")