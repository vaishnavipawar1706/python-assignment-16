'''write program which contains one fun that accept one number from user and returns true of no is divisible by 5 otherwise return false '''

def ChkDiv(no):

    if no % 5 == 0:
        return True
    else:
        return False


def main():

    value = int(input("Enter a number: "))

    ret = ChkDiv(value)

    print(ret)


if __name__ == "__main__":
    main()