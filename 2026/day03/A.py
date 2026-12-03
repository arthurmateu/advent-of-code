matrix = []
res = 0

for line in open("puzzle.txt"):
    line = list(line.strip())
    matrix.append(line)

ROWS = COLS = len(matrix)

def is_square(r, c, i):
    if 0 <= r < ROWS and 0 <= c < COLS and 0 <= r+i < ROWS and 0 <= c+i < COLS:
        if matrix[r][c] == matrix[r][c+i] == matrix[r+i][c] == matrix[r+i][c+i] == "#":
            #print(f"Matrix at ({r}, {c}) - ({r+i}, {c}) - ({r}, {c+i}) - ({r+i}, {c+i})")
            return 1
    return 0


for r in range(ROWS):
    for c in range(COLS):
        for i in range(1, COLS):
            res += is_square(r, c, i)

print(res)