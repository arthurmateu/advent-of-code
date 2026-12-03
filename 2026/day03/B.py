matrix = []
res = 0

for line in open("puzzle.txt"):
    line = list(line.strip())
    matrix.append(line)

ROWS = COLS = len(matrix)

def is_square(r, c, i):
    if 0 <= r < ROWS and 0 <= c < COLS and 0 <= r+i < ROWS and 0 <= c+i < COLS and matrix[r][c] == "#":
        cur = 0

        for j in range(0, COLS):
            if 0 <= c-j < COLS and 0 <= r+i+j < ROWS and matrix[r][c] == matrix[r+j][c+i] == matrix[r+i][c-j] == matrix[r+i+j][c+i-j] == "#":
                #print(f"Matrix at ({r}, {c}) - ({r+j}, {c+i}) - ({r+i}, {c-j}) - ({r+i+j}, {c+i-j})")
                cur += 1
            
        return cur
    return 0


for r in range(ROWS):
    for c in range(COLS):
        for i in range(1, COLS):
            res += is_square(r, c, i)

print(res)