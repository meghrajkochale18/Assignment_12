def Numbers(No) :

    for i in range(1,No + 1) :
        print(i, end=" ")
    return

def main():
    value = int(input("Enter a number : "))

    Numbers(value)

if __name__ == "__main__" :
    main()