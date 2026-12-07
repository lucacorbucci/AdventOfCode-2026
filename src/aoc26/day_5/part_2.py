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
                r = str(value) + b
                if len(r) > 4:
                    return value
                else:
                    return int(r)
        case b if b.startswith("*"):
            r = value * int(str(b)[1:])
            if len(str(r)) > 4:
                return value
            return r
        case b if b.startswith("/"):
            return value // int(str(b)[1:])
        case b if "->" in b:
            A, B = map(int, b.split("->"))
            return int(str(value).replace(str(A), str(B)))
        case "oct":
            r = int(oct(value)[2:])
            if len(str(r)) > 4:
                return value
            return r
        case "bksp":
            return int(str(value)[:-1] or "0")
        case _:
            raise ValueError(f"Unknown button: {button}")


def bfs(buttons: set[str]) -> int:
    queue = deque([0])
    visited = set()
    while queue:
        current_value = queue.popleft()
        visited.add(current_value)
        for button in buttons:
            new_value = press_button(current_value, button)
            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)
    return sum(visited)


buttons = read_input("input.txt")
print(bfs(buttons))
