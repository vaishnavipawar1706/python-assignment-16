'''write a program which accept number from user and check where that no is positive or negative or zero'''

def ChkNum(no):

    if no > 0:
        print("Positive number")
    elif no < 0:
        print("Negative number")
    else:
        print("Zero")


def main():

    value = int(input("Enter a number: "))

    ChkNum(value)


if __name__ == "__main__":
    main()