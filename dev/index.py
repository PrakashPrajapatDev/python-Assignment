
with open("out.txt", "r", encoding="utf-8") as file:
    count = 0
    t = "python"

    for line in file:
        words = line.lower().split()

        for word in words:
            if word == t:
                count += 1

print("Occurrences => ", count)
