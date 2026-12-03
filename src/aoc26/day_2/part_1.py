import bisect


def open_file(file_path: str) -> list[str]:
    with open(file_path, "r") as f:
        return list(f.read())


def travel(
    queues: dict[str, list[int]], program: list[str], waypoints_size: int
) -> int:
    distance = 0
    position = 0

    for instruction in program:
        if instruction not in queues:
            raise ValueError(f"Invalid instruction: {instruction}")

        queue = queues[instruction]
        next_index = bisect.bisect_right(queue, position)
        next_position = queue[next_index] if next_index < len(queue) else queue[0]
        distance += (next_position - position) % waypoints_size
        position = next_position

    return distance


def create_queues(waypoints: str) -> dict[str, list[int]]:
    queues = {}
    for index, color in enumerate(waypoints):
        if color not in queues:
            queues[color] = []
        queues[color].append(index)
    return queues


waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
program = open_file("./input.txt")
queues = create_queues(waypoints)
print(travel(queues, program, len(waypoints)))
