def read_data(file_path: str)-> list[str]:
    with open(file_path, "r") as f:
        lines = f.readlines()
    return [l.strip() for l in lines]

def parse_data(input: list[str])-> tuple[str, int, int]:
    seed = input[0].split()[1]
    start = int(input[1].split()[2])
    length = int(input[2].split()[2])

    return seed, start, length

def expand_string(seed: str, start: int, length: int)-> str:
    cur_string = seed
    i = 1
    target_end =  start + length
    while len(cur_string) < target_end:
        str2copy = cur_string[i-1:2*(i-1)+1][::-1]
        # print(f"{len(cur_string)=} {target_end=} {cur_string=} {str2copy=}")
        cur_string += str2copy
        i+=1
    return cur_string[start-1:target_end-1]
    


if __name__ == "__main__":
    data = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8"
    ]
    seed, start, length = parse_data(data)
    print(seed, start, length)

    password = expand_string( seed, start, length)
    print(password)

    data = read_data("input/day8")
    seed, start, length = parse_data(data)
    print(seed, start, length)

    password = expand_string( seed, start, length)
    print(password)