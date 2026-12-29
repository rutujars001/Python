def CountDigits(No):
    Count = 0

    while(No != 0):
        Count = Count + 1
        No = No // 10

    return Count

def main():
    Num = int(input("Enter a number: "))
    Result = CountDigits(Num)

    print("The number of digits is: ", Result)

if __name__ == "__main__":
    main()