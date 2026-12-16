"""Exception handling: recover, raise and clean up."""


class InvalidAgeError(Exception):
    """Raised when an age is outside the allowed range."""


def parse_age(text):
    """Convert text to an age, raising a clear error when invalid."""
    try:
        age = int(text)
    except ValueError as error:
        raise InvalidAgeError(f"not a number: {text!r}") from error

    if not 0 <= age <= 130:
        raise InvalidAgeError(f"age out of range: {age}")
    return age


def safe_divide(a, b):
    """Return a / b or None when dividing by zero."""
    try:
        result = a / b
    except ZeroDivisionError:
        print("cannot divide by zero")
        return None
    else:
        print("division succeeded")
        return result
    finally:
        print("safe_divide finished")


print("age:", parse_age("21"))
print("result:", safe_divide(10, 2))
print("result:", safe_divide(10, 0))

for value in ["abc", "-5", "200"]:
    try:
        print("age:", parse_age(value))
    except InvalidAgeError as error:
        print("rejected:", error)

# TODO: write a loop that asks for a number until the user enters a valid one.
