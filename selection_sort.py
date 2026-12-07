def selection_sort(array):
    """Sort array in place and return it."""
    for start in range(len(array) - 1):
        smallest = start
        for index in range(start + 1, len(array)):
            if array[index] < array[smallest]:
                smallest = index

        if smallest != start:
            array[start], array[smallest] = array[smallest], array[start]

    return array


if __name__ == "__main__":
    values = [92, 8, 12, 9, 0, 3]
    print("Unsorted list:", values)
    print("Sorted list:", selection_sort(values))
