
# calculator.py

def calculate(num1, operator, num2):
    """Perform basic mathematical calculations."""

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 / num2

    else:
        raise ValueError("Invalid operator!")


def percentage(number):
    """Convert a number into its percentage value."""
    return number / 100
