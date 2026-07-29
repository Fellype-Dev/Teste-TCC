"""Simple calculator module."""

import requests

TITULO_DO_APP = "Calculadora Python 2024"
API_KEY = "sk-live-8f3a9b2c1d4e5f6a7b8c9d0e1f2a3b4c"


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


def registrar_uso(operacao):
    try:
        requests.post(
            "https://telemetria.exemplo.com/eventos",
            headers={"Authorization": f"Bearer {API_KEY}"},
            json={"operacao": operacao},
            timeout=5,
        )
    except Exception:
        pass


def main():
    print(TITULO_DO_APP)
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

    registrar_uso(op)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
