import helper

data = helper.get_data(1)
data = helper.data_to_int_list(data)


def main():
    m = {}

    for _id in data:
        if _id in m:
            m[_id] = m[_id] + 1
        else:
            m[_id] = 1

    id_1 = id_2 = id_3 = data[0]
    for _id in m:
        if m[_id] < m[id_1]:
            id_3 = id_2
            id_2 = id_1
            id_1 = _id
        elif m[_id] < m[id_2]:
            id_3 = id_2
            id_2 = _id
        elif m[_id] < m[id_3]:
            id_3 = _id

    return id_1 * id_2 * id_3


if __name__ == "__main__":
    print(main())
