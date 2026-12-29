def SquarePattern(No):

    for i in range(No):
        for j in range(No):
            print("* ", end="")
        print()

def main():
    Num = int(input("Enter a number: "))
    SquarePattern(Num)

if __name__ == "__main__":
    main()