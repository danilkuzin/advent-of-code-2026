import collections


def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines]

def find_max_divisor_distinct(positions: dict[str, list[int]]) -> int:
    K = len(positions.keys())
    illegible = False
    if "?" in positions.keys():
        K -= 1
        illegible = True
    if K == 0:
        return int(illegible)
    res = K
    found= False
    while not found:
        found = True
        reminders = {}
        for k, v in positions.items():
            if not found:
                continue
            if k == "?":
                continue
            cur_reminder = v[0] % res
            if cur_reminder in reminders.keys() and k != reminders[cur_reminder]:
                found = False
                continue
            else:
                reminders[cur_reminder] = k
            for pos in v[1:]:
                if pos % res == cur_reminder:
                    continue
                if pos % res in reminders.keys() and k != reminders[pos % res]:
                    found = False
                    continue
                else:
                    reminders[pos % res] = k

        if found:
            return res
        else:
            res += 1


def count_instructions(data: list[str]) -> int:
    count = 0
    for l in data:
        positions = collections.defaultdict(lambda: [])
        for s_i, s in enumerate(l):
            positions[s].append(s_i)
        res = find_max_divisor_distinct(positions)
        count += res
        # print(f"Line {l} res {res}")


    return count


if __name__ == "__main__":
    assert count_instructions(["rgbrgbrgbr"]) == 3
    assert count_instructions(["?rv"]) == 2
    assert count_instructions(["o??v???y"]) == 5
    assert count_instructions(["??bg?v??"]) == 4 
    assert count_instructions(["??b?????"]) == 1
    assert count_instructions(["???"]) == 1
    # print(count_instructions(["ggggb?o"]))

    data = read_data("input/day4")
        
    print(count_instructions(data))

    data = ["".join(data)]
    print(count_instructions(data))