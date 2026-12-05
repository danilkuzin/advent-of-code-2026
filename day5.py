from typing import Callable

def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.read()
    return lines.strip()

def parse_command(cmd: str)-> Callable[[int], int]:
    if cmd.isdigit():
        return lambda x: 10*x + int(cmd)
    if cmd[0] == "*":
        return lambda x: x * int(cmd[1:])
    if cmd[0] == "/":
        return lambda x: int(x / int(cmd[1:]))
    if (start:=cmd.find("->"))>0:
        c1 = cmd[:start]
        c2 = cmd[start+2:]
        def fn1(x: int) -> int:
            res = []
            for s in str(x):
                if s == c1:
                    res.append(c2)
                else:
                    res.append(s)
            return int("".join(res))
        return fn1
    if cmd == "oct":
        return lambda x: int(format(x, "o"))
    if cmd == "bksp":
        return lambda x: int(x / 10) if x > 0 else 0
    raise Exception
    

def parse_input(input: str)-> list[Callable[[int], int]]:
    start = 0
    res = []
    for i in range(len(input)):
        if input[i] == "[":
            start = i
        if input[i] == "]":
            cmd = parse_command(input[start+1:i])
            res.append(cmd)
    return res



def reachable_in_n(inp: list[Callable[[int], int]], n: int, reached: int)-> set[int]:
    res = set([reached])
    if n== 1:
        for cmd in inp:
            res.add(cmd(reached))
    else:
        reached_before = reachable_in_n(inp, n-1, reached)
        for r in reached_before:
            for cmd in inp:
                r2 = cmd(r)
                res.add(r2)

    return res

def reachable_dig(inp: list[Callable[[int], int]], d: int, reached: int)-> set[int]:
    res = set([reached])
    new_r = []
    last_added = []

    for rr in res:
        for cmd in inp:
            r = cmd(rr)
            if r not in res and r not in new_r:
                new_r.append(r)
    res = res | set(new_r)   
    last_added = new_r
    new_r = []

    while last_added:
        for rr in last_added:
            for cmd in inp:
                r = cmd(rr)
                if r not in res and r not in new_r:
                    if len(str(r)) <= d:
                        res.add(r)
                        new_r.append(r)
        last_added = new_r
        res = res | set(new_r)   
        new_r = []

    return res



if __name__ == "__main__":
    t1 = reachable_in_n(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]"), 3, 0)
    assert t1 == set([0,1,2,4,5,8,9,11,13,36,40,49,81,89,99,119,121,143,729,819,891,999]), t1

    res = reachable_in_n(parse_input(read_data("input/day5")), 3, 0)
    print(sum(res))

    t2 = reachable_dig(parse_input("[9] [*9] [/2] [1->9] [oct] [bksp]"), 4, 0)
    assert sum(t2) == 35332647, sum(t2)

    res2 = reachable_dig(parse_input(read_data("input/day5")), 4, 0)
    print(sum(res2))
