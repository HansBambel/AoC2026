from functools import cache
from itertools import chain, product
from pathlib import Path

input_data = []


@cache
def calc(num: str, instructions: str | tuple) -> str:
    if isinstance(instructions, str):
        match instructions:
            case "bksp":
                new_num = num[:-1] if len(num) > 1 else "0"
            case "oct":
                new_num = oct(int(num))[2:]
            case x if "->" in x:
                left, right = x.split("->")
                new_num = num.replace(left, right)
            case x if "*" in x:
                new_num = str(int(num) * int(instructions[1:]))
            case x if "/" in x:
                new_num = str(int(num) // int(instructions[1:]))
            case _:
                new_num = num + instructions if num != "0" else instructions
    else:
        single, rest = instructions[0], instructions[1:]
        if len(rest) == 1:
            rest = rest[0]
        temp = calc(num, single)
        new_num = calc(temp, rest)

    return new_num


def solve(input_file: str):
    global input_data
    data_file = Path(__file__).with_name(input_file).read_text()
    input_data = data_file.replace("[", "").replace("]", "").split(" ")

    all_numbers = []
    for i in range(2, 4):
        instructions = product(input_data, repeat=i)
        all_numbers.append([int(calc("0", instruction)) for instruction in instructions])
    all_numbers.append([int(calc("0", instruction)) for instruction in input_data])

    all_numbers = list(set(chain(*all_numbers)))

    return sum(all_numbers)


if __name__ == "__main__":
    print("#" * 10 + " Part 1 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == 4268

    result = solve("input.txt")
    print(result)

    # #### Part 2 ####
    print("#" * 10 + " Part 2 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == 35332647

    result = solve("input.txt")
    print(result)
