def calculate(a,b):
    add = a+b
    sub = a-b
    mul = a*b
    div = a/b if b != 0 else None
    return add, sub, mul, div
def display_results(a, b):
    add, sub, mul, div = calculate(a, b)
    print(f"Addition: {add}")
    print(f"Subtraction: {sub}")
    print(f"Multiplication: {mul}")
    if div is not None:
        print(f"Division: {div}")
    else:
        print("Division: Undefined (division by zero)")
if __name__ == "__main__":
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    display_results(a, b)


