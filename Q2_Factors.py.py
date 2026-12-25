def Factors(No):

    for i in range(1, No + 1):
        if (No % i == 0):
            print(i, end=" ")

def main():
    value = int(input("Enter a number : "))

    Factors(value)

if __name__ == "__main__":
    main()