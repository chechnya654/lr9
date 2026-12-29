import re


def sum_lines(in_name, out_name):
    with open(in_name, encoding="utf-8") as f_in, \
         open(out_name, "w", encoding="utf-8") as f_out:
        for line in f_in:
            numbers = re.findall(r"-?\d+", line)
            total = sum(int(n) for n in numbers)
            f_out.write(str(total) + "\n")


sum_lines("numbers_task7.txt", "sums_task7.txt")

with open("sums_task7.txt", encoding="utf-8") as f:
    print(f.read())
