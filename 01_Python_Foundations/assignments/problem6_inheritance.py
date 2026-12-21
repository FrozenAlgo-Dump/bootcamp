R, C, G = map(int, input().split())
row_moves = [-1, -1, -1, 0, 0, 1, 1, 1]
col_moves = [-1, 0, 1, -1, 1, -1, 0, 1]

grid = []

for i in range(R):
    row = list(input().strip())
    grid.append(row)
    
for generation in range(G):
    new_grid = []

    for r in range(R):
        new_row = []

        for c in range(C):
            alive = 0
            
            for i in range(8):
                nr = r + row_moves[i]
                nc = c + col_moves[i]
                if 0 <= nr < R and 0 <= nc < C:
                    if grid[nr][nc] == "*":
                        alive += 1
                        
            cell = grid[r][c]

            if cell == "*":
                if alive == 2 or alive == 3:
                    new_cell = "*"
                else:
                    new_cell = "."
            else:
                if alive == 3:
                    new_cell = "*"
                else:
                    new_cell = "."
                    
            new_row.append(new_cell)

        new_grid.append(new_row)

    previous_grid = grid
    grid = new_grid

    if generation == G - 1:
        stable = (previous_grid == grid)
    
for row in grid:
    print("".join(row))

alive_count = sum(row.count("*") for row in grid)

print(f"Alive: {alive_count}")
if stable:
    print("STABLE")
else:
    print("EVOLVING")