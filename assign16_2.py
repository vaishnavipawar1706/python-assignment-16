'''#write a program which contains one func named ChkNum() which accept one parameter as number if number is even then it should display "Even number" otherwise
display "Odd number"'''

def ChkNum(no):

    if no % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


def main():

    value = int(input("Enter a number: "))

    ChkNum(value)


if __name__ == "__main__":
    main()