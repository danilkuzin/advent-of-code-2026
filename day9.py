def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines]

def points_right(data: list[str], i: int, j: int) -> bool:
    r = len(data)
    c = len(data[0])
    if i < 0 or i >= r or j < 0 or j >= c:
        return False
    return data[i][j] in ["-", "F", "L"]


def points_down(data: list[str], i: int, j: int) -> bool:
    r = len(data)
    c = len(data[0])
    if i < 0 or i >= r or j < 0 or j >= c:
        return False
    return data[i][j] in ["|", "F", "7"]


def points_left(data: list[str], i: int, j: int) -> bool:
    r = len(data)
    c = len(data[0])
    if i < 0 or i >= r or j < 0 or j >= c:
        return False
    return data[i][j] in ["-", "J", "7"]


def points_up(data: list[str], i: int, j: int) -> bool:
    r = len(data)
    c = len(data[0])
    if i < 0 or i >= r or j < 0 or j >= c:
        return False
    return data[i][j] in ["|", "J", "L"]


def fill_pass(data: list[str]) -> bool:
    r = len(data)
    c = len(data[0])
    filled = False
    for i in range(r):
        for j in range(c):
            if data[i][j] == ".":
                if (points_right(data, i, j - 1) and points_down(data, i - 1, j)) or (
                    (
                        not points_left(data, i, j + 1)
                        and (j == c - 1 or not data[i][j + 1] == ".")
                    )
                    and (
                        not points_up(data, i + 1, j)
                        and (i == r - 1 or not data[i + 1][j] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "J" + data[i][j + 1 :]
                    filled = True
                elif (points_left(data, i, j + 1) and points_up(data, i + 1, j)) or (
                    (
                        not points_right(data, i, j - 1)
                        and (j == 0 or not data[i][j - 1] == ".")
                    )
                    and (
                        not points_down(data, i - 1, j)
                        and (i == 0 or not data[i - 1][j] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "F" + data[i][j + 1 :]
                    filled = True
                elif (points_right(data, i, j - 1) and points_up(data, i + 1, j)) or (
                    (
                        not points_down(data, i - 1, j)
                        and (i == 0 or not data[i - 1][j] == ".")
                    )
                    and (
                        not points_left(data, i, j + 1)
                        and (j == c - 1 or not data[i][j + 1] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "7" + data[i][j + 1 :]
                    filled = True
                elif (points_down(data, i - 1, j) and points_left(data, i, j + 1)) or (
                    (
                        not points_right(data, i, j - 1)
                        and (j == 0 or not data[i][j - 1] == ".")
                    )
                    and (
                        not points_up(data, i + 1, j)
                        and (i == r - 1 or not data[i + 1][j] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "L" + data[i][j + 1 :]
                    filled = True
                elif (points_right(data, i, j - 1) and points_left(data, i, j + 1)) or (
                    (
                        not points_down(data, i - 1, j)
                        and (i == 0 or not data[i - 1][j] == ".")
                    )
                    and (
                        not points_up(data, i + 1, j)
                        and (i == r - 1 or not data[i + 1][j] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "-" + data[i][j + 1 :]
                    filled = True
                elif (points_down(data, i - 1, j) and points_up(data, i + 1, j)) or (
                    (
                        not points_right(data, i, j - 1)
                        and (j == 0 or not data[i][j - 1] == ".")
                    )
                    and (
                        not points_left(data, i, j + 1)
                        and (j == c - 1 or not data[i][j + 1] == ".")
                    )
                ):
                    data[i] = data[i][:j] + "|" + data[i][j + 1 :]
                    filled = True

    return filled


print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def fill_full(data: list[str]):
    filled = True
    while filled:
        filled = fill_pass(data)

def print_time(data: list[str]):
    r = len(data)
    c = len(data[0])
    res = 0
    for i in range(r):
        for j in range(c):
            if data[i][j] in print_times:
                res += print_times[data[i][j]] * (1 + i + j*1000)

    return res


if __name__ == "__main__":
    example1 = [
        "...#..",
        "......",
        "F...F.",
        "L..7..",
        "......",
        "...#..",
    ]
    example2 = [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        "..........",
    ]
    fill_full(example1)
    print(example1)
    print(print_time(example1))

    fill_full(example2)
    print(example2)
    print(print_time(example2))

    data = read_data("input/day9")
    fill_full(data)
    print(print_time(data))


