import helper

data = helper.get_data(2)

def main():
    pattern = "roygbv"
    w = 0
    d = 0

    for nxt in data:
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
