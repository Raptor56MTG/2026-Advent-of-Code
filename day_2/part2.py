with open('day2.txt', 'r') as file:
    instructions = file.readline()
    sorted_instructions = ""
    for letter in ['r', 'v', 'b', 'g', 'y', 'o']:
        for instruction in instructions:
            if instruction == letter:
                sorted_instructions += letter
    position = 0
    spaces_moved = 0
    movement_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    for instruction in sorted_instructions:
        target = movement_dict[instruction]
        if target == position:
            spaces_moved += 6
        else:
            spaces_moved += (target - position) % 6
        position = movement_dict[instruction]
    print(spaces_moved)
