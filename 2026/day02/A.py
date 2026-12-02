res = 0
total = "roygbv" * 10000

for line in open("puzzle.txt"):
    line = line.strip()
    for i in range(60000):
        if total[i] == line[0]:
            line = line[1:]
        if not line: 
            res = i
            break

print(res)