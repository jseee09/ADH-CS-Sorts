numbers = [21, 4, 17, 2, 8, 11]
for x in range(len(numbers)-1):
    for y in range(len(numbers)-1-x):
        if numbers[y] > numbers[y+1]:
            temp = numbers[y]
            numbers[y] = numbers[y+1]
            numbers[y+1] = temp
print(numbers)
