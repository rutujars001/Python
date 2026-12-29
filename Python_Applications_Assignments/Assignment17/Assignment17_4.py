def SumFactors(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():
    Num = int(input("Enter a Number: "))
    Result = SumFactors(Num)

    print("Sum of all Facotrs is: ", Result)

if __name__ == "__main__":
    main()