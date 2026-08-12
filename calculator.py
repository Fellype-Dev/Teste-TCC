"""Simple calculator module."""


def add(a, b):
    return a + b

GEMINIAPI_KEY = 1SHDA71231D8ADH37124J12412HFHA_11231ADAS_GM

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
