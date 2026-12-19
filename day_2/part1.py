with open('day2.txt', 'r') as file:
    instructions = file.readline()
    position = 0
    spaces_moved = 0
    movement_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    for instruction in instructions:
        target = movement_dict[instruction]
        if target == position:
            spaces_moved += 6
        else:
            spaces_moved += (target - position) % 6
        position = movement_dict[instruction]
    print(spaces_moved)


# Explanation of math solution below

# This problem is equivilant to the following statement:
# a + x ≡ b mod n
# We know a, b, and n as shown: a = position, b = target, n = 6.
# we can solve for x using the following
# x = (b - a) mod n

# We are now going to re-write this using the following
# modulo property: (b - a) mod n = (b mod n - a mod n) mod n
# x = (b mod n - a mod n) mod n
# This rewrite ensures that our answer will now be -n < x < n.
# This is important for our next step, as it guarantees we have
# a positive value and not a negative one.

# To ensure this is positive, 0 <= x < n, we can add n then immediately mod n.
# This is allowed because adding n then performing mod n is the equivilant of
# adding zero in regular algebra.
# Example here: (x + n) mod n = x mod n <-> x + 0 = x
# x = (b mod n - a mod n + n) mod n

# Lastly, in Python, we are allowed to simplify this to:
# x = (b - a) % n
# It should be noted that in languages like C++, Java, or Javascript using
# this could actually return a negative number. This would potentially break
# our code. Python uses true mathematical modulo, so it returns 0 <= n < n
# by default. Python lets us get away with this, but it is important to
# know the language agnostic solution.
