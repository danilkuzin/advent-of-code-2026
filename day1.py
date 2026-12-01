import heapq
import functools

def read_data(file_path: str)-> list[int]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [int(l) for l in lines]

def most_common(nums: list[int], n: int)-> list[int]:
    counts = {}
    for i in nums:
        counts[i] = counts.get(i, 0) + 1

    heap = []
    for k, v in counts.items():
        heapq.heappush(heap, (v, k))
        if len(heap) > n:
            heapq.heappop(heap) 
    return [h[1] for h in heap]

def least_common(nums: list[int], n: int)-> list[int]:
    counts = {}
    for i in nums:
        counts[i] = counts.get(i, 0) + 1

    heap = []
    for k, v in counts.items():
        heapq.heappush_max(heap, (v, k))
        if len(heap) > n:
            heapq.heappop_max(heap) 
    return [h[1] for h in heap]

def answer(mc: list[int]) -> int:
    return functools.reduce(lambda x, y: x*y, mc)

if __name__ == "__main__":
    data = read_data("input/day1")
    mc = most_common(data, 3)
    lc = least_common(data, 3)
    print(answer(mc))
    print(answer(lc))