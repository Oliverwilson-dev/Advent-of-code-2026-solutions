from collections import Counter

def distance(instruction_index: int, current_index: int) -> int:
    if instruction_index == current_index:
        return 6
    return (instruction_index - current_index + 6) % 6

def solution_part1(instructions: str) -> int:
    current_index: int = 0
    possible_chars = "roygbv"
    char_index_lookup: dict[str, int] ={
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }
    running_total: int = 0
    for ch in instructions:
        dist_between_chars = distance(char_index_lookup[ch], current_index)
        running_total += dist_between_chars
        current_index = (current_index + dist_between_chars) % 6
    return running_total

def solution_part2(instructions: str) -> int:
    counts = Counter(instructions)
    result: str = ""
    optimal_block_order = "rvbgyo"
    for color in optimal_block_order:
        result += color * counts[color]
    return solution_part1(result)

puzzle_input = """
bbvrgrbgogrbvrbgbrrbgogbvgbvrgvgbvrgovboggrovvvgvrgvrvogrrrbvgrbrggbbvbrgbgvvrrogvvobvgggrbogvvvbororobv
gggbgbgrogvrgvvggbbvvbrggbgvgvggbovgbrrvrgrgggrgbrgbgbgobvbvvbbbbgbvgvrrrgrgrgrbggobbgbgvbvgrbgbrbvrovvv
vbroobgvbbogovgroogbvgrvrgggvrroobgvbbgvorgvgogbobgobvvgoggrbrgbrgbgbbgogbvgrobbbvgvvgvrgbrbgbgvggrrbrov
gggbrbvrgborrggvbbvbgbvrgvbvrbgggbrovgbobbvgrvbboggrrrbbrborovogvrrbororgvbrbobgovbbbvrbogvbogvgvbrorbbr
bbggrogggbrgobbrggoogrogvrbvvrgvgvgggbvovobrvggvggbrbggrvboorbborbbggbrgggvgvgbogbbrogvbrggvrogrvvgvgbbv
ovgrgbgbgvvgvrvrbbrggbgvbbvbbbrbvborrbvvrgbrorbvvrvggboogbrvorbbovbgrrggbrvogvgvggbvbvgorggggrvrvvogbvor
gvgbgggvggrgovbvgrvboovgovbbgorgovgbgoboggrvvvbgbvvvvvbbogvrbrvogrbrgvggrrrgbvgbbgrgbbggbrbgvrbgorbvbvgv
gbbobrbbbobgvvvogvvvrbrgvvbgbbgogrgrgggvrrogbrbrrrbrrgbvrvbvrvovbvgbbbbgggggvbgbvgrgbbvbvgrgvrovvgvrggvvg
vboborbrbobgbrbggbvrvgogbbgggvbvbvbbbrggbggvbrvbgrrbvgvgbgoogbgrrgrgrvrrvgrbbbggvvbbobobvvoobrrvvvvbrbbog
rvoobogbgorvbgrbgbvbgvvvobrbbgvgborrobrrgbbrogvorggborbrgvogvrobv

"""
def main():
    print("Example(roygbv)")
    print(solution_part1("roygbv"))
    print("-------")
    print("Part 1 answer")
    print(solution_part1(puzzle_input.replace("\n", "").strip()))
    print("-------")
    print("Part 2 answer")
    print(solution_part2(puzzle_input.replace("\n", "").strip()))

if __name__ == "__main__":
    main()
