def IsDivisible(No):
    return No % 5 == 0

def main():
    Num = int(input("Enter a number: "))
    Result = IsDivisible(Num)
    print(Result)

if __name__ == "__main__":
    main()