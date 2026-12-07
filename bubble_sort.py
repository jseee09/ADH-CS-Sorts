def bubble_sort(array):
    """Sort array in place and return it."""
    end = len(array) - 1
    while end > 0:
        last_swap = 0
        for left in range(end):
            right = left + 1
            if array[left] > array[right]:
                array[left], array[right] = array[right], array[left]
                last_swap = left

        # The suffix after the last swap is already in order.
        end = last_swap

    return array


if __name__ == "__main__":
    values = [5, 13, 19, 6, 3]
    print("Unsorted list:", values)
    print("Sorted list:", bubble_sort(values))
