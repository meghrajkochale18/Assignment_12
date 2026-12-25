def NumbersReverse(No) :

    for i in range(No,0,-1) :
        print(i, end=" ")
    return

def main():
    value = int(input("Enter a number : "))

    NumbersReverse(value)

if __name__ == "__main__" :
    main()