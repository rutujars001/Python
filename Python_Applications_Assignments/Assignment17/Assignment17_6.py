def InvertedRightAngledTriangle(No):

    for i in range(No, 0, -1):
        for j in range(i):
            print("* ", end="")
        print()

def main():
    Num = int(input("Enter a number: "))
    InvertedRightAngledTriangle(Num)

if __name__ == "__main__":
    main()

