with open('day_1.txt', 'r') as file:
    numbers = {}
    for line in file:
        number = line.rstrip()
        if number not in numbers:
            numbers[number] = 1
        else:
            numbers[number] += 1
    sorted_numbers = sorted(numbers.items(), key=lambda x: x[1])
    result = 1
    for term in sorted_numbers[-3:]:
        result *= int(term[0])
    print(result)
