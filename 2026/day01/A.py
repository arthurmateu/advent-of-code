from collections import defaultdict

d = defaultdict(int)

for line in open("puzzle.txt"):
    line = int(line.strip())
    d[line] += 1

b = 0
res = 1
for _, num in sorted([(t, n) for n, t in sorted(d.items())], reverse=True):
    if b == 3: break
    b += 1
    res *= num

print(res)