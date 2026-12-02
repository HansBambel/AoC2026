from pathlib import Path

input_data = []


def solve(paths: str):

    pointer = "r"
    length = 0
    for i in paths:
        length += costs[pointer][i]
        pointer = i

    return length


def solve2(paths: str):
    pointer = "r"
    length = 0
    for p in "rvbgyo":
        if p not in paths:
            continue
        length += (paths.count(p) - 1) * 6
        length += costs[pointer][p]
        pointer = p

    return length


if __name__ == "__main__":
    waypoints = "roygbv"
    costs = {}
    for start, x in enumerate(waypoints):
        dist = {}
        for end, y in enumerate(waypoints):
            if x == y:
                dist[y] = 6
            elif start < end:
                dist[y] = end - start
            else:
                dist[y] = 6 - (start - end)
        costs[x] = dist
    print("#" * 10 + " Part 1 " + "#" * 10)

    result_ex = solve("obbvb")
    print(result_ex)
    assert result_ex == 16
    result_ex = solve("roygbv")
    print(result_ex)
    assert result_ex == 11
    result_ex = solve("vbgyor")
    print(result_ex)
    assert result_ex == 30
    result_ex = solve("vvvvvv")
    print(result_ex)
    assert result_ex == 35

    paths = Path(__file__).with_name("input.txt").read_text().strip()
    result = solve(paths)
    print(result)

    # #### Part 2 ####
    print("#" * 10 + " Part 2 " + "#" * 10)
    result_ex = solve2("rybryb")
    print(result_ex)
    assert result_ex == 32
    result_ex = solve2("vrvbvg")
    print(result_ex)
    assert result_ex == 33
    result_ex = solve2("groovyyoyo")
    print(result_ex)
    assert result_ex == 55
    result_ex = solve2("roygbvroygbvroygbv")
    print(result_ex)
    assert result_ex == 103

    result = solve2(paths)
    print(result)
