def Vowel(A):

    if (A in "aeiouAEIOU"):
        print("Vowel")
    else:
        print("Consonant")

    return


def main():
    char = input("Enter a character : ")

    Vowel(char)


if __name__ == "__main__":
    main()