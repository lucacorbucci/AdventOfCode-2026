from collections import Counter
from math import prod


def open_input() -> list[int]:
    with open("input.txt") as f:
        data: list[int] = [int(x) for x in f.read().splitlines()]

    return data


def count_less_common(input_data: list[int], n: int) -> list[int]:
    counter = Counter(input_data)
    return [value for value, _ in counter.most_common()[-n:]]


input_data = open_input()
most_common_counts = count_less_common(input_data, 3)

print(prod(most_common_counts))
