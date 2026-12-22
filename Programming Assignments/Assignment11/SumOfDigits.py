def SumOfdigits(No):
    Sum = 0
    while(No != 0):
        Sum = Sum + (No % 10)
        No = No // 10

    return Sum

def main():
    Num = int(input("Enter a Number: "))
    print("Sum of the Digits is: ", SumOfdigits(Num))

if __name__ == "__main__":
    main()