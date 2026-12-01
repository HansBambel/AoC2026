from collections import defaultdict
from pathlib import Path

input_data = []


def solve(input_file: str, highest: bool = True):
    global input_data
    data_file = Path(__file__).with_name(input_file).read_text()
    input_data = data_file.split("\n")

    data = defaultdict(int)
    for line in input_data:
        data[line] += 1

    occs = sorted(data.values(), reverse=highest)
    ids = [int(i) for i, occ in data.items() if occ in occs[:3]]
    print(ids)
    result = 1
    for x in ids:
        result *= x
    return result


if __name__ == "__main__":
    print("#" * 10 + " Part 1 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == 186276

    result = solve("input.txt")
    print(result)

    # #### Part 2 ####
    print("#" * 10 + " Part 2 " + "#" * 10)
    result_ex = solve("ex1.txt", highest=False)
    print(result_ex)
    assert result_ex == 193050

    result = solve("input.txt", highest=False)
    print(result)
