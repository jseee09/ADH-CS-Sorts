def binary_search(values,target):
    low = 0
    high = len(values) -1 ]
    while low <= high: 
        mid = (low + high) //2
        if values[mid] == target:
            return mid
        elif values[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

values = [2, 5, 8, 12, 16, 23, 38]
print(binary_search(values, 5))  # Expected: 1
print(binary_search(values, 6))  # Expected: -1
print(binary_search([], 5))      # Expected: -1
