import json

english_data = """
cat - кошка
dog - собака
home - домашняя папка, дом
mouse - мышь, манипулятор мышь
to do - делать, изготавливать
to make - изготавливать
"""

with open("en-ru.txt", 'w', encoding="utf-8") as file:
    file.write(english_data)

русско_английский = {}

with open("en-ru.txt", 'r', encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        if " - " in line:
            eng, rus = line.split(" - ", 1)
        elif " – " in line:
            eng, rus = line.split(" – ", 1)
        else:
            continue
        for r in rus.split(", "):
            if r not in русско_английский:
                русско_английский[r] = []
            if eng not in русско_английский[r]:
                русско_английский[r].append(eng)

with open("ru-en.txt", 'w', encoding="utf-8") as file:
    for r in sorted(русско_английский.keys()):
        file.write(f"{r} – {', '.join(sorted(русско_английский[r]))}\n")

print(open("ru-en.txt", 'r', encoding="utf-8").read())