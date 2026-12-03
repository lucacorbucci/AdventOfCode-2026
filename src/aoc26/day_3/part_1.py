def is_valid_position(pos_x, pos_y, grid, distance):
    if pos_x + distance < len(grid) and pos_y + distance < len(grid[0]):
        return (
            grid[pos_x + distance][pos_y] == "#"
            and grid[pos_x][pos_y + distance] == "#"
            and grid[pos_x + distance][pos_y + distance] == "#"
        )
    return False


def count_squares(grid):
    unique_squares = set()
    for pos_x in range(len(grid)):
        for pos_y in range(len(grid[0])):
            if grid[pos_x][pos_y] == "#":
                distance = 1
                while pos_y + distance < len(grid[0]):
                    if is_valid_position(pos_x, pos_y, grid, distance):
                        unique_squares.add((pos_x, pos_y, distance))
                    distance += 1

    return len(unique_squares)


def read_grid(file_path: str) -> list[list[str]]:
    with open(file_path, "r") as f:
        return [list(line.strip()) for line in f]


grid = read_grid("./input.txt")
valid_cells = []

print(count_squares(grid))
