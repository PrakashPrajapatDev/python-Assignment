
with open("out.txt", "r", encoding="utf-8") as file:
    result = ""

    for line in file:
        text = line.strip()

        if text != "":
            name, mark = text.split()
            mark = int(mark)

            if mark >= 40:
                result += name + " Pass\n"
            else:
                result += name + " Fail\n"

with open("result.txt", "w", encoding="utf-8") as file:
    file.write(result)

