def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a,b):
    if b == 0:
        return "Error! cannot divide by zero"
    return a / b

def calculator():
    print("Simple Calculator")
    print("------------------")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Choose operation (1/2/3/4): ")

    a = float(input("Enter your first number"))
    b = float(input("Enter your second number"))

    if choice == "1":
        print("Result:",add(a, b))
    elif choice == "2":
        print("Result:", subtract(a ,b))
    elif choice == "3":
        print("Result:" ,multiply(a ,b))
    elif choice == "4":
        print("Result:", divide(a, b))
    else:
        print("Invalid choice!")
        
calculator()