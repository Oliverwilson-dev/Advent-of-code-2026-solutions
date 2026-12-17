import heapq
from pathlib import Path

#Day1 solutions (:

def solution_part1(ids_as_str: str) -> int:
    try:
        ids: list[int] = [int(x) for x in ids_as_str.strip().splitlines()]
    except ValueError:
        print("Fatal error: ValueError")
        #returns -1 on failure
        return -1
    #id->frequency
    frequency_lookup: dict[int, int] = {}
    for id in ids:
        if id in frequency_lookup:
            frequency_lookup[id] += 1
        else:
            frequency_lookup[id] = 1
    heap = []
    for id, frequency in frequency_lookup.items():
        #frequency goes first since we want the heap to store the lowest frequency at the root node
        item = (frequency, id)
        if len(heap) < 3:
            heapq.heappush(heap, item)
        elif frequency > heap[0][0]:
            heapq.heapreplace(heap, item)

    result = 1
    for id, frequency in heap:
        result *= frequency
    return result

def solution_part2(ids_as_str: str):
    try:
        ids = [int(x) for x in ids_as_str.strip().splitlines()]
    except ValueError:
        print("Fatal error: ValueError")
        return -1
    frequency_lookup: dict[int, int] = {}
    for id in ids:
        if id in frequency_lookup:
            frequency_lookup[id] += 1
        else:
            frequency_lookup[id] = 1
    heap = []
    for id, frequency in frequency_lookup.items():
        item = (frequency, id)
        if len(heap) < 3:
            heapq.heappush_max(heap, item)
        elif frequency < heap[0][0]:
            heapq.heapreplace_max(heap, item)
    result = 1
    for id, frequency in heap:
        result *= frequency
    return result

day1_ids_example = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

if __name__ == "__main__":
    print(solution_part1(day1_ids_example))
    BASE_DIR = Path(__file__).parent
    puzzle_input_file_path = BASE_DIR / "puzzle_input.txt"
    with open(puzzle_input_file_path, "r") as puzzle_file:
        puzzle_input = puzzle_file.read()
    print("Puzzle solution part 1")
    print(solution_part1(puzzle_input))
    print("Puzzle solution part 2")
    print(solution_part2(puzzle_input))
