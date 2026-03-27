"""Build a pyramid-shaped tower, as an array/list of strings, given a positive
 integer number of floors. A tower block is represented with "*" character.

For example, a tower with 3 floors looks like this:

[
  "  *  ",
  " *** ",
  "*****"
]
"""


def tower_builder(n_floors: int) -> list[str]:
    l1 = []
    flors = list(range(1, n_floors + 1))
    i = 1

    for x in flors:
        s = n_floors - i

        l1.append((" " * s) + ("*" * (x + i - 1)) + (" " * s))

        i += 1

    return l1


print(tower_builder(1))

# ['  *  ', ' *** ', '*****']
