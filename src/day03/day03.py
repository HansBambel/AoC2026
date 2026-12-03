from pathlib import Path

input_set = set()


def check_square(top_left: tuple[int, int], sq_size: int) -> bool:
    y, x = top_left
    return (
        (y, x) in input_set
        and (y + sq_size, x) in input_set
        and (y, x + sq_size) in input_set
        and (y + sq_size, x + sq_size) in input_set
    )


def check_rotated(input_set: set[tuple[int, int]]) -> int:
    squares = 0

    for p1 in input_set:
        for p2 in input_set:
            if p1 == p2:
                continue
            dy = p2[0] - p1[0]
            dx = p2[1] - p1[1]

            p3 = (p1[0] + dx, p1[1] - dy)
            p4 = (p2[0] + dx, p2[1] - dy)

            if p3 in input_set and p4 in input_set:
                squares += 1

    return squares // 4  # divide by 4 because we do multiple counts of the same square


def solve(input_file: str, part2: bool = False):
    global input_set
    data_file = Path(__file__).with_name(input_file).read_text()
    input_data = data_file.split("\n")

    input_set = {(y, x) for x in range(len(input_data)) for y in range(len(input_data)) if input_data[y][x] == "#"}

    squares = 0
    squares2 = 0
    size = len(input_data)
    for y, x in input_set:
        for sq_size in range(1, size - max(y, x)):
            squares += check_square(top_left=(y, x), sq_size=sq_size)
    if part2:
        squares2 += check_rotated(input_set)
    return squares2 if part2 else squares


if __name__ == "__main__":
    print("#" * 10 + " Part 1 " + "#" * 10)
    result_ex = solve("ex1.txt")
    print(result_ex)
    assert result_ex == 1

    result_ex = solve("ex2.txt")
    print(result_ex)
    assert result_ex == 5
    result_ex = solve("ex3.txt")
    print(result_ex)
    assert result_ex == 30

    result = solve("input.txt")
    print(result)

    # #### Part 2 ####
    print("#" * 10 + " Part 2 " + "#" * 10)
    result_ex = solve("ex7.txt", part2=True)
    print(result_ex)
    assert result_ex == 6
    result_ex = solve("ex4.txt", part2=True)
    print(result_ex)
    assert result_ex == 6
    result_ex = solve("ex5.txt", part2=True)
    print(result_ex)
    assert result_ex == 5
    result_ex = solve("ex6.txt", part2=True)
    print(result_ex)
    assert result_ex == 196

    result = solve("input.txt", part2=True)
    print(result)
