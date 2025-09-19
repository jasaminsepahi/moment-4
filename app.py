def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Kan ej dela med 0!"
    return a / b

while True:
    print("\n==== CALCULATOR ====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    choice = input("Select an option (1-5): ")

    if choice == '5':
        print("slut")
        break

    if choice in ['1', '2', '3', '4']:
        num1 = input("numer1: ")
        num2 = input("numer2: ")

        if choice == '1':
            result = add(num1, num2)
        elif choice == '2':
            result = subtract(num1, num2)
        elif choice == '3':
            result = multiply(num1, num2)
        elif choice == '4':
            result = divide(num1, num2)

        print("Result:", result)
    else:
        print("Invalid option. Please choose a number from 1 to 5.")
