
with open("out.txt", "r", encoding="utf-8") as file:
    even = ""
    odd = ""

    for line in file:
        text = line.strip()

        if text != "":
            num = int(text)

            if num % 2 == 0:
                even += str(num) + "\n"
            else:
                odd += str(num) + "\n"

with open("even.txt", "w", encoding="utf-8") as file:
    file.write(even)

with open("odd.txt", "w", encoding="utf-8") as file:
    file.write(odd)
