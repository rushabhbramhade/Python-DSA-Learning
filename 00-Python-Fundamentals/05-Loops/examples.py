"""Loops: for, while, range, break, continue and accumulators."""

# for over a range
for number in range(1, 6):
    print("number:", number)

# Accumulator pattern
total = 0
for number in range(1, 101):
    total += number
print("sum 1..100:", total)

# while loop
countdown = 3
while countdown > 0:
    print("countdown:", countdown)
    countdown -= 1

# break and continue
for number in range(1, 10):
    if number == 3:
        continue       # skip 3
    if number == 7:
        break          # stop before 7
    print("visited:", number)

# enumerate gives the index and the value
for index, letter in enumerate("cat"):
    print(index, letter)

# zip walks two sequences together
names = ["Ana", "Bo", "Cy"]
scores = [90, 85, 77]
for name, score in zip(names, scores):
    print(name, "scored", score)

# TODO: print only the odd numbers from 1 to 20 using continue.
