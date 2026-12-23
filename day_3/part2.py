with open('day3.txt', 'r') as file:
    total_squares = 0   
    total_rotations = 0
    grid = [[x for x in line.strip()] for line in file.readlines()]
    sizes = [x for x in range(2, len(grid) + 1)]
    for size in sizes:
        for i in range(0, len(grid) - size + 1):
            for j in range(0, len(grid) - size + 1):
                offset = size - 1
                # apply rotation formula
                for rotation in range(0, size - 1):
                    square = [grid[i][j + rotation],
                              grid[i + rotation][j + offset],
                              grid[i + offset - rotation][j],
                              grid[i + offset][j + offset - rotation]]
                    if "." not in square:
                        total_squares += 1
    print(total_squares)
