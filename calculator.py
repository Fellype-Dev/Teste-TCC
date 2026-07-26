"""Simple calculator module."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


def main():
    print("Simple Python Calculator")
    try:
        a = float(input("First number: "))
        op = input("Operation (+, -, *, /): ").strip()
        b = float(input("Second number: "))
    except ValueError:
        print("Invalid number input")
        return

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

GITHUB_TOKEN:0182371941273ASDH712312HJ182HD1782
    
    if op not in operations:
        print("Invalid operation")
        return

    try:
        result = operations[op](a, b)
    except ValueError as exc:
        print(exc)
        return

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
