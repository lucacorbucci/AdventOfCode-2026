from collections import deque


def read_input(file_path: str) -> set[str]:
    with open(file_path, "r") as f:
        return {str(x[1:-1]) for x in f.read().split(" ")}


def press_button(value: int, button: str) -> int:
    match button:
        case b if b.isdigit():
            if value == 0:
                return int(b)
            else:
                return int(str(value) + b)
        case b if b.startswith("*"):
            return value * int(str(b)[1:])
        case b if b.startswith("/"):
            return value // int(str(b)[1:])
        case b if "->" in b:
            A, B = map(int, b.split("->"))
            return int(str(value).replace(str(A), str(B)))
        case "oct":
            return int(oct(value)[2:])
        case "bksp":
            return int(str(value)[:-1] or "0")
        case _:
            raise ValueError(f"Unknown button: {button}")


def bfs(buttons: set[str], depth: int) -> int:
    queue = deque([(0, 0)])
    results = []
    while queue:
        current_value, current_depth = queue.popleft()
        if current_depth == depth:
            results.append(current_value)
        else:
            for button in buttons:
                new_value = press_button(current_value, button)
                queue.append((new_value, current_depth + 1))
    return sum(set(results))


buttons = read_input("input.txt")
print(bfs(buttons, 3))
