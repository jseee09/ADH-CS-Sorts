def bubble_sort(array):
    for x in range(len(array) - 1, 0, -1):
        for i in range(x):
            if array[i] > array[i + 1]:
                array[i], array[i + 1] = array[i + 1], array[i]
    return array

print(bubble_sort([5, 13, 19, 6, 3]))
