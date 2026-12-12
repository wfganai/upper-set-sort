from collections import Counter


def upper_set_sort(arr, descending=False):
    if not arr:
        return []

    # 1. Expansion Phase (Materializing the upper set for each element)
    raw_array = []
    for a in arr:
        for b in arr:
            if (a >= b) if descending else (a <= b):
                raw_array.append(a)

    # 2. Frequency and Rank Extraction
    k = Counter(arr)
    f_r = Counter(raw_array)
    m = {v: f_r[v] / k[v] for v in k}

    # 3. Reconstruction Phase
    sorted_unique = sorted(k.keys(), key=lambda v: m[v], reverse=True)
    result = []
    for v in sorted_unique:
        result.extend([v] * k[v])

    return result


if __name__ == "__main__":
    num = int(input("Please specify the number of entries: "))
    data = []
    for _ in range(num):
        raw = int(input("Please enter your number: "))
        data.append(raw)

    print("Ascending: ", upper_set_sort(data))
    print("Descending:", upper_set_sort(data, descending=True))
