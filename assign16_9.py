#write a program which display first 10 even numbers on screen

def Display(no):

    for i in range(1, no + 1):
        print(i * 2)


def main():

    value = int(input("Enter how many even numbers you want: "))

    Display(value)


if __name__ == "__main__":
    main()