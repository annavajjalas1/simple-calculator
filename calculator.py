#!/usr/bin/env python3
"""
Simple console calculator
Supports +, -, *, /
Run: python calculator.py
"""

def calculate(a: float, b: float, op: str) -> float:
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError("Invalid operator")

def get_number(prompt: str) -> float:
    while True:
        val = input(prompt).strip()
        if val.lower() in ("exit", "quit", "q"):
            raise SystemExit("Bye!")
        try:
            return float(val)
        except ValueError:
            print("Invalid number — try again or type 'exit' to quit.")

def get_operator() -> str:
    ops = ['+', '-', '*', '/']
    while True:
        op = input("Choose operation (+, -, *, /): ").strip()
        if op in ops:
            return op
        if op.lower() in ("exit", "quit", "q"):
            raise SystemExit("Bye!")
        print("Invalid operation. Choose one of + - * /")

def main():
    print("Simple Calculator — type 'exit' anytime to quit.")
    while True:
        try:
            a = get_number("Enter first number: ")
            op = get_operator()
            b = get_number("Enter second number: ")
            result = calculate(a, b, op)
            print(f"\nResult: {a} {op} {b} = {result}\n")
        except ZeroDivisionError as e:
            print("Error:", e)
        except SystemExit as e:
            print(e)
            break
        except Exception as e:
            print("Unexpected error:", e)

if __name__ == "__main__":
    main()
