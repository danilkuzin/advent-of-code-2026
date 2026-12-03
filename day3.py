def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    lines = [l.strip() for l in lines]
    return lines

def count_squares(data: list[str])->int:
    rows = len(data)
    cols = len(data[0])
    assert rows == cols, f"{rows=} {cols=}"

    counts = 0

    for row in range(rows-1):
        for start in range(cols-1):
            for end in range(start+1, cols):
                if data[row][start] == "#" and data[row][end] == "#" and end-start < rows-row and data[row + (end-start)][start] == "#" and data[row + (end-start)][end] == "#":
                    counts += 1

    return counts

def count_rotated(data:list[str])-> int:
    rows = len(data)
    cols = len(data[0])
    assert rows == cols, f"{rows=} {cols=}"

    counts = 0

    for row in range(rows-1):
        for start in range(cols-1):
            for corner in range(start+1, cols):
                for end in range(row,rows):
                    if data[row][start] == "#" and data[end][corner] == "#" and end+corner-start < rows and corner+row-end < cols and row + corner-start < rows and start+row-end >=0 and data[end+corner-start][corner+row-end] == "#" and data[row + corner-start][start+row-end] == "#":
                        counts += 1

    return counts


if __name__ == "__main__":
    assert count_squares(
        [
            "#...#", 
            ".....", 
            ".....", 
            ".....", 
            "#...#"
        ]
    ) == 1
    assert count_squares(
        [
            ".#..#",
            ".....",
            ".....",
            ".#..#",
            "....."
        ]
    ) == 1
    assert count_squares(
        [
            ".....",
            ".....",
            ".##..",
            ".##..",
            "....."
        ]
    ) == 1
    assert count_squares(
        [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#"
        ]
    ) == 1
    assert count_squares(
        [
            "#..#",
            ".##.",
            ".##.",
            "#..#"
        ]
    ) == 2
    assert count_squares(
        [
            "#...#",
            ".....",
            "..#.#",
            ".....",
            "#.#.#"
        ]
    ) == 2
    assert count_squares(
        [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#"
        ]
    ) == 2
    assert count_squares(
        [
            ".##..",
            ".##.#",
            ".....",
            "#.##.",
            "..##."
        ]
    ) == 2
    assert count_squares(
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#"
        ]
    ) == 5
    assert count_squares(
        [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####"
        ]
    ) == 30

    assert count_rotated(
        [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#"
        ]
    )==1
    assert count_rotated(
        [
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#."
        ]
    )==1
    assert count_rotated(
        [
            "..#..",
            ".....",
            "#...#",
            ".....",
            "..#.."
        ]
    )==1
    assert count_rotated(
        [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#...."
        ]
    )==1
    assert count_rotated(
        [
            "#..#..#",
            ".......",
            ".......",
            "#..#..#",
            ".......",
            ".......",
            "#..#..#"
        ]
    )==6
    assert count_rotated(
        [
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#.."
        ]
    )==6
    assert count_rotated(
        [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#"
        ]
    )==5
    assert count_rotated(
        [
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######"
        ]
    )==196

    data = read_data("input/day3")
    
    print(count_squares(data))
    print(count_rotated(data))