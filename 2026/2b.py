import helper

data = helper.get_data(2)
data = helper.data_to_str_list(data)


def main():
    total_traveled = 0

    for step in range(len(data)):
        longest_distance_instruction, traveled = get_longest_distance_instruction(data[step:], total_traveled)
        total_traveled += traveled

        for i in range(step, len(data)):
            if data[i] == longest_distance_instruction:
                data[i] = data[step]
                data[step] = longest_distance_instruction
                break

    return total_traveled


def get_longest_distance_instruction(options, w):
    options = list(set(options))

    distances = [0] * len(options)

    for i in range(len(options)):
        distances[i] = get_distance(options[i], w)

    mx = distances[0]
    mx_i = 0
    for i in range(len(options)):
        if distances[i] > mx:
            mx = distances[i]
            mx_i = i

    return options[mx_i], mx


def get_distance(nxt, w):
    pattern = "roygbv"
    d = 0

    d += 1
    w += 1
    w %= len(pattern)

    while True:
        if pattern[w] == nxt:
            break
        d += 1
        w += 1
        w %= len(pattern)

    return d


if __name__ == "__main__":
    print(main())
