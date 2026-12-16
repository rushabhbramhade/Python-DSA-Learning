"""Modules and packages: imports, the main guard and local modules."""

import math
import random
from datetime import date

import greetings


def main():
    print(greetings.hello("Rushabh"))
    print("square root of 81:", math.sqrt(81))
    print("pi:", round(math.pi, 4))
    print("random number:", random.randint(1, 10))
    print("today:", date.today())


if __name__ == "__main__":
    main()

# TODO: create math_helpers.py with area() and perimeter() functions,
# import it here, and call both functions.
