def count_squares(grid):
    valid_cells = set()
    for pos_x in range(len(grid)):
        for pos_y in range(len(grid[0])):
            if grid[pos_x][pos_y] == "#":
                valid_cells.add((pos_x, pos_y))

    unique_squares = set()
    for x1, y1 in valid_cells:
        for x2, y2 in valid_cells:
            if (x1, y1) != (x2, y2):
                v = (x2 - x1, y2 - y1)
                rotated_v = (v[1], -v[0])
                p3 = x1 + rotated_v[0], y1 + rotated_v[1]
                p4 = x2 + rotated_v[0], y2 + rotated_v[1]
                if p3 in valid_cells and p4 in valid_cells:
                    unique_squares.add(frozenset([(x1, y1), (x2, y2), p3, p4]))
    return len(unique_squares)


def read_grid(file_path: str) -> list[list[str]]:
    with open(file_path, "r") as f:
        return [list(line.strip()) for line in f]


grid = read_grid("./input.txt")

print(count_squares(grid))
