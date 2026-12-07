from pathlib import Path

input_data = []


def locate(term: str) -> tuple[int, int]:
    to_decode = ""
    for i in input_data:
        if i.startswith(f"{term} is "):
            to_decode = i.split(f"{term} is ")[1]
            break

    if to_decode.startswith("at "):
        a, b = to_decode.split("at ")[1].split(",")
        return int(a), int(b)
    elif " from " in to_decode:
        deviation, point = to_decode.split(" from ")
        other_point = locate(point)
        y, x = deviation.split(",")
        return other_point[0] + int(y), other_point[1] + int(x)
    elif "between " in to_decode:
        a, b = to_decode.split("between ")[1].split(" and ")
        point_a = locate(a)
        point_b = locate(b)
        return (point_a[0] + point_b[0]) // 2, (point_a[1] + point_b[1]) // 2
    else:
        raise Exception("Unexpected format")


def solve(input_file: str) -> tuple[int, int]:
    global input_data
    data_file = Path(__file__).with_name(input_file).read_text()
    input_data = data_file.split("\n")

    coords = locate("SHOVEL")
    return coords


if __name__ == "__main__":
    print("#" * 10 + " Part 1 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == (10185, 13797)

    result = solve("input.txt")
    print(result)

    # #### Part 2 ####
    print("#" * 10 + " Part 2 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == 1337

    result = solve("input.txt")
    print(result)
