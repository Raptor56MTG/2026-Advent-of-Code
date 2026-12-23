# Day 3 Notes

This contains the explanation for the math used to solve this problem. This was heavily used to figure out part 2.

## Explanation of Array Solution

Part one is based on understanding two dimensional arrays and how to navigate them. Once you can do that, just iterate over them with increasing square sizes while staying within bounds and you will get your answer.

Part two was a bit daunting, but after some rumination, I made the following observation

rotation formula
[0, 0] [0, 4] ----> [0, 1] [1, 4] = [y, x + 1] [y + 1, x]
[4, 0] [4, 4] ----> [3, 0] [4, 3] = [y - 1, x] [y, x - 1]

When we have a square, we can take each corner and move them clockwise along the side of the square to get every rotation. The formula above tells us how to move each corner. We can determine how far to move each corner based on the original size of the square. With some careful adjustments and ensuring we account for off by one errors, this will give us our answer.

A helpful printing function was used below to help debug some off by one errors.

```python
def print_attempt(grid, tl, tr, bl, br):
    """Useful for visualization / debugging rotations.
    print_attempt(grid, (i, j + rotation),
                  (i + rotation, j + offset),
                  (i + offset - rotation, j),
                  (i + offset, j + offset - rotation))
    """
    display = [["." for _ in range(0, len(grid[j]))] for j in range(0, len(grid))]
    display[tl[0]][tl[1]] = "#"
    display[tr[0]][tr[1]] = "#"
    display[bl[0]][bl[1]] = "#"
    display[br[0]][br[1]] = "#"
    for row in display:
         print(row)
    print("-" * 50)
```