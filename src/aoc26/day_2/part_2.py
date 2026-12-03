from collections import Counter


def open_file(file_path: str) -> list[str]:
    with open(file_path, "r") as f:
        return list(f.read())


def update_counter(counter: Counter, key: str) -> None:
    counter[key] -= 1
    if counter[key] == 0:
        del counter[key]

def cache_distances(waypoints, program):
    colors = set(program)
    next_positions = {index: {} for index in range(len(waypoints))}

    for index in range(len(waypoints)):
        for color in colors: 
            next_index = (index + 1) % len(waypoints)
            while waypoints[next_index] != color:
                next_index = (next_index + 1) % len(waypoints)
            next_positions[index][color] = next_index

    return next_positions

def compute_max_distance(waypoints, counter_instructions, next_positions):
    current_position = 0
    total_distance = 0
    waypoints_size = len(waypoints)
    
    while counter_instructions:
        current_max_distance = -1
        for instruction in counter_instructions:
            distance = (next_positions[current_position][instruction] - current_position) % waypoints_size
            if distance > current_max_distance:
                current_max_distance = distance
                best_instruction = instruction
        total_distance += current_max_distance
        current_position = next_positions[current_position][best_instruction]
        update_counter(counter_instructions, best_instruction)
        
    return total_distance


waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
program = open_file("./input.txt")
next_positions = cache_distances(waypoints, program)
print(compute_max_distance(waypoints, Counter(program), next_positions))
