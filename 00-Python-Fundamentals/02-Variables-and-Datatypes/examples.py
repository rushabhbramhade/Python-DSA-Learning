"""Variables and data types: storing and inspecting values."""

name = "Rushabh"
age = 20
salary = 399999.0
is_online = True

print(type(name), "=", name)
print(type(age), "=", age)
print(type(salary), "=", salary)
print(type(is_online), "=", is_online)

# Conversion between types.
age_text = "21"
age_number = int(age_text)
print("Next year:", age_number + 1)

price = 19.99
print("Rounded price:", int(price))  # truncates, does not round

# None means "no value yet".
middle_name = None
print("Middle name:", middle_name)

# TODO: add your own variables and print their types.
