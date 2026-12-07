def bubble_sort(array):
    for end in range(len(array) - 1, 0, -1):
        for i in range(end):
            if array[i] > array[i + 1]:
                array[i], array[i + 1] = array[i + 1], array[i]
    return array


if __name__ == "__main__":
    print(bubble_sort([5, 13, 19, 6, 3]))
