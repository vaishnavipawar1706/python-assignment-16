# write program which accept name from user and display length of its name

def NameLength(name):

    return len(name)


def main():

    name = input("Enter your name: ")

    result = NameLength(name)

    print("Length of name is:", result)


if __name__ == "__main__":
    main()