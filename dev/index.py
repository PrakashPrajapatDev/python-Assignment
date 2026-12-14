
with open("out.txt", "r", encoding="utf-8") as file:
    clean = ""

    for line in file:
        text = line.strip()

        if text != "":
            clean += text + "\n"

with open("clean.txt", "w", encoding="utf-8") as file:
    file.write(clean)
