def read_data(file_path: str)-> str:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return lines[0]

def move(data: str)->int:
    coords = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    mult = len(coords)
    cur_pos = 0
    for s in data:
        if s not in coords:
            continue
        coord = coords[s]
        loc_pos = cur_pos % mult
        if loc_pos < coord:
            cur_pos += (coord - loc_pos)
        else:
            cur_pos += (coord - loc_pos) + mult
    return cur_pos

def rearranged(data: str)->int:
    counts = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
    mult = 6
    for s in data:
        if s not in counts:
            continue
        counts[s] += 1
    cur_pos = 0
    last_idx = 0
    for idx, (opt, count) in enumerate(counts.items()):
        if count > 0:
            cur_pos += last_idx-idx
            cur_pos += (count) * mult
            last_idx = idx
    return cur_pos


if __name__ == "__main__":
    assert move("obbvb") == 16, move("obbvb")
    assert move("roygbv") == 11, move("roygbv")
    assert move("vbgyor") == 30, move("vbgyor")
    assert move("vvvvvv") == 35, move("vvvvvv")

    assert rearranged("rybryb") == 32, rearranged("rybryb")
    assert rearranged("vrvbvg") == 33, rearranged("vrvbvg")
    assert rearranged("groovyyoyo") == 55, rearranged("groovyyoyo")
    assert rearranged("roygbvroygbvroygbv") == 103, rearranged("roygbvroygbvroygbv")
                
    data = read_data("input/day2")

    print(move(data))
    print(rearranged(data))