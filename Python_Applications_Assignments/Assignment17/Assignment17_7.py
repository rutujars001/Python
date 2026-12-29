def NumberSquare(No):

    for i in range(1, No+1):
        for j in range(1, No+1):
            print(j," ", end="")
        print()

def main():
    Num = int(input("Enter a number: "))
    NumberSquare(Num)

if __name__ == "__main__":
    main()

