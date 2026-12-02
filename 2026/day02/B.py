from collections import Counter

res = 0
total = "roygbv" * 10000

for line in open("puzzle.txt"):
    line = list(line.strip())
    # first rearrange
    cnt = Counter(line)
    line = "r" * cnt["r"] +\
            "v" * cnt["v"] +\
            "b" * cnt["b"] +\
            "g" * cnt["g"] +\
            "y" * cnt["y"] +\
            "o" * cnt["o"]

    # then calculate
    for i in range(60000):
        if total[i] == line[0]:
            line = line[1:]
        if not line: 
            res = i + 6 # evil magic number
            break

print(res)