def is_valid_position(pos_x, pos_y, grid, distance):
    if pos_x + distance < len(grid) and pos_y + distance < len(grid[0]):
        return (
            grid[pos_x + distance][pos_y] == "#"
            and grid[pos_x][pos_y + distance] == "#"
            and grid[pos_x + distance][pos_y + distance] == "#"
            and grid[pos_x][pos_y] == "#"
        )
    return False


def is_inside_grid(pos_y, grid):
    return pos_y < len(grid[0])


def search_squares(pos_x, pos_y, grid):
    squares = []
    distance = 1
    while is_inside_grid(pos_y + distance, grid):
        if is_valid_position(pos_x, pos_y, grid, distance):
            squares.append((pos_x, pos_y, distance))
        distance += 1
    return squares


def count_squares(grid, positions):
    unique_squares = set()
    while positions:
        pos_x, pos_y = positions.pop(0)
        # print(f"Searching for squares starting from position ({pos_x}, {pos_y})")
        squares = search_squares(pos_x, pos_y, grid)
        for square in squares:
            unique_squares.add(square)

    return len(unique_squares)


def read_grid(file_path: str) -> list[list[str]]:
    with open(file_path, "r") as f:
        return [list(line.strip()) for line in f.readlines()]


grid = read_grid("./input.txt")
print(grid)
positions = []
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            positions.append((i, j))

print(positions)
print(count_squares(grid, positions))
