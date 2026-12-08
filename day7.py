
def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines]

LOCATION = 0
FROM = 1
BETWEEN = 2

def parse_input(data: list[str])-> dict:
    res = {}
    for line in data:
        parts = line.split()
        if parts[0] in res:
            raise Exception(parts[0])
        if parts[1] == "is" and parts[2] == "at":
            res[parts[0]] = {"type": LOCATION, "depends": [], "location": [int(p) for p in parts[3].split(",")]}
        elif parts[1] == "is" and parts[3] == "from":
            res[parts[0]] = {"type": FROM, "depends": [parts[4]], "location": [int(p) for p in parts[2].split(",")]}
        elif parts[1] == "is" and parts[2] == "between" and parts[4] == "and":
            res[parts[0]] = {"type": BETWEEN, "depends": [parts[3], parts[5]], "location": None}
        else:
            raise Exception
    return res


def resolve(what: str, input: dict)-> tuple[int, int]:
    known = {}
    def resolve_int(t):
        if t in known:
            return known[t]
        target = input[t]
        if target["type"] == LOCATION:
            known[t] = target["location"]
        elif target["type"] == FROM:
            t1 = target["location"]
            t2 = resolve_int(target["depends"][0])
            known[t] = (t1[0] + t2[0], t1[1] + t2[1])
        elif target["type"] == BETWEEN:
            t1 = resolve_int(target["depends"][0])
            t2 = resolve_int(target["depends"][1])
            known[t] = ((t1[0] + t2[0])//2, (t1[1] + t2[1])//2)
        return known[t]
    return resolve_int(what)


if __name__ == "__main__":
    inp = parse_input(
        [
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
        ]
    )
    print(resolve("SHOVEL", inp))

    data = read_data("input/day7")
    inp = parse_input(data)
    print(resolve("SHOVEL", inp))
    # TODO solve part 2
    print(resolve("X", inp))




