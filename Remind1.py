def math(a, b):
    def add(a, b):
        return a + b
    def subtract(a, b):
        return a - b
    def multiply(a, b):
        return a * b
    def divide(a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b
    print("The results of the operations are:")
    print('Addition: ', add(a, b))        # Output: 8
    print('Subtraction: ', subtract(a, b))   # Output: 2 
    print('Multiplication: ', multiply(a, b))   # Output: 15
    print('Division: ', divide(a, b))     # Output: Error: Division by zero
    

a = input("Enter the first number: ")
b = input("Enter the second number: ")

math(int(a), int(b))