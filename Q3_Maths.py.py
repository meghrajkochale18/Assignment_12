def Maths(a, b):
    return print("Addition is :", a + b) ,print("Subtraction is :", a - b), print("Multiplication is :", a * b), print("Division is :", a / b)

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    Maths(value1, value2)

if __name__ == "__main__":
    main()