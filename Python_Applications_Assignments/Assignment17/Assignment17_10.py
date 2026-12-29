def SumDigits(No):
    Sum = 0

    while(No != 0):
        Sum = Sum + (No % 10)
        No = No // 10

    return Sum

def main():
    Num = int(input("Enter a number: "))
    Ans = SumDigits(Num)

    print("The sum of all digits is: ", Ans)

if __name__ == "__main__":
    main()