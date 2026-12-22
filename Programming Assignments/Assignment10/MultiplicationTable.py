def Table(No):
    for i in range(1, 11):
        print(i * No)


def main():
    Num = int(input("Enter a number: "))
    Table(Num)

if __name__ == "__main__":
    main()