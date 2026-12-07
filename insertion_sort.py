def insertion_sort(array):
    for i in range(1, len(array)):
        value = array[i]
        while i > 0 and array[i - 1] > value:
            array[i] = array[i - 1]
            i -= 1
        array[i] = value
    return array


if __name__ == "__main__":
    print(insertion_sort([22, 66, 11, 32, 231, 121, 6, 0]))
