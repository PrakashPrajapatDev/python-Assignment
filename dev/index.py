
with open("out.txt", "r", encoding="utf-8") as file:
    total = 0
    count = 0

    for line in file:
        text = line.strip()

        if text != "":
            total += int(text)
            count += 1

with open("report.txt", "w", encoding="utf-8") as file:
    if count > 0:
        file.write("Total: " + str(total) + "\n")
        file.write("Average: " + str(total / count) + "\n")
    else:
        file.write("No marks available\n")


