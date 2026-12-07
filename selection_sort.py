def selection_sort(array):
    for i in range(len(array) - 1):
        smallest = i
        for x in range(i + 1, len(array)):
            if array[x] < array[smallest]:
                smallest = x
        array[i], array[smallest] = array[smallest], array[i]
    return array


print(selection_sort([92, 8, 12, 9, 0, 3]))
