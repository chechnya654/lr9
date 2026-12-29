def first_difference(name1, name2):
    with open(name1, encoding="utf-8") as f1, \
         open(name2, encoding="utf-8") as f2:
        number = 0
        for line1, line2 in zip(f1, f2):
            number += 1
            if line1.rstrip("\n") != line2.rstrip("\n"):
                return number
    return 0




print("a и b:", first_difference("a.txt", "b.txt"))  # 3
print("a и c:", first_difference("a.txt", "c.txt"))  # 0
