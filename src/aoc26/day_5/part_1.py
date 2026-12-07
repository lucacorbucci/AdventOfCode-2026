from dataclasses import dataclass
from functools import cache


@dataclass
class TreeNode:
    value: int
    children: list["TreeNode"]


def read_input(file_path: str) -> set[str]:
    with open(file_path, "r") as f:
        return set([str(x[1:-1]) for x in f.read().split(" ")])


@cache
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


def bfs(node: TreeNode, buttons: set[str], depth: int) -> int:
    queue = [(node, 0)]
    results = []
    while queue:
        current_node, current_depth = queue.pop(0)
        if current_depth == depth:
            results.append(current_node.value)
        else:
            for button in buttons:
                new_value = press_button(current_node.value, button)
                new_node = TreeNode(value=new_value, children=[])
                current_node.children.append(new_node)
                queue.append((new_node, current_depth + 1))
    return sum(set(results))


buttons = read_input("input.txt")
initial_node = TreeNode(value=0, children=[])
print(bfs(initial_node, buttons, 3))
