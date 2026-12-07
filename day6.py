from collections import defaultdict
import operator
import sys

def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines]

def build_adjacency_matrix(data: list[str])->dict[int, list[int]]:
    res = defaultdict(lambda: [])
    for line in data:
        parts = line.split("-")
        assert len(parts)==2
        start = int(parts[0])
        ends = parts[1].split(",")
        ends = [int(e) for e in ends]
        for end in ends:
            res[start].append(end)
            res[end].append(start)
    return res

def find_corners(input: dict[int, list[int]]) -> list[int]:
    res = []
    for k, v in input.items():
        if len(v) == 2:
            res.append(k)

    
    return res

def bfs(input: dict[int, list[int]], start: int, find: int | None = None) -> int:
    cur_depth = 0
    seen = set([start])
    children = input[start]
    future = []
    children = [c for c in children if c not in seen]
    # print(f"bfs from {start=} {seen=} {children=}")
    while children:
        cur_depth += 1
        if find and find in children:
            return cur_depth
        for v in children:
            for vv in input[v]:
                if vv not in seen and vv not in children and vv not in future:
                    future.append(vv)
        seen = seen | set(children)
        children = future
        future = []
    return cur_depth



def find_center(input: dict[int, list[int]])->int:
    cur_center = 0
    cur_minmax = sys.maxsize
    maxes = {}
    for k in input.keys():
        maxes[k] = bfs(input, k)
        if maxes[k] < cur_minmax:
            cur_minmax = maxes[k]
            cur_center = k
    return cur_center



if __name__ == "__main__":
    data = [
        "7-8","6-9,8","1-4,6","5-7,6,2","9-2,4","3-1","8-3"
    ]
    input = build_adjacency_matrix(data)
    print(input)
    center = find_center(input)
    print(center)
    data = read_data("input/day6")
    input = build_adjacency_matrix(data)
    # center = find_center(input)
    # print(center)
    corners = find_corners(input)
    print(corners)
    distances0 = [bfs(input, corners[0], corners[1]), bfs(input, corners[0], corners[2]), bfs(input, corners[0], corners[2])]
    min_distance = min(distances0)
    neigbour_corner = distances0.index(min_distance)
    print(f"neigbour_corners: {corners[0], corners[neigbour_corner+1]}")

    dist_a = {k: bfs(input, k, corners[0]) for k in input.keys()}
    dist_b = {k: bfs(input, k, corners[neigbour_corner+1]) for k in input.keys()}

    print(f"{dist_a[1]=} {dist_a[2]=} {dist_a[3]=}")
    print(f"{dist_b[1]=} {dist_b[2]=} {dist_b[3]=}")

    def transform(da, db):
        a  = (da + db - neigbour_corner) / 2
        return (a, da - a)

    # print(f"{transform(dist_a[1], dist_b[1])=} {transform(dist_a[2], dist_b[2])=} {transform(dist_a[3], dist_b[3])=}")
    our = [transform(dist_a[1], dist_b[1]), transform(dist_a[2], dist_b[2]), transform(dist_a[3], dist_b[3])]
    print(f"{our=}")
    known = [(47,30), (29,59), (56,35)]
    iknown = [(v1, v2) for (v2, v1) in known]

    print([list(map(operator.sub,o, k)) for o, k in zip(our, known)])
    print([list(map(operator.sub,o, k)) for o, k in zip(our, iknown)])  # all same -6 in first 
    print([list(map(operator.add,o, k)) for o, k in zip(our, known)])
    print([list(map(operator.add,o, k)) for o, k in zip(our, iknown)])  # all same 40 in second

    res_2026 = transform(dist_a[2026], dist_b[2026])
    print(40-res_2026[1], 6+res_2026[0])

        
                 


