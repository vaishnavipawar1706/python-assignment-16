#write a program which accept number from user and print that number of "*" on screen
def Display(no):

    for i in range(no):
        print(" * ", end="")


def main():

    value = int(input("Enter a number: "))

    Display(value)


if __name__ == "__main__":
    main()