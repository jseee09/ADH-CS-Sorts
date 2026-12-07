def insertion_sort(array):
    """Sort array in place and return it."""
    for index in range(1, len(array)):
        value = array[index]
        if array[index - 1] <= value:
            continue

        position = index
        while position > 0 and array[position - 1] > value:
            array[position] = array[position - 1]
            position -= 1
        array[position] = value

    return array


if __name__ == "__main__":
    values = [22, 66, 11, 32, 231, 121, 6, 0]
    print("Unsorted list:", values)
    print("Sorted list:", insertion_sort(values))
