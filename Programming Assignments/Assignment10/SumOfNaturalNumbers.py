def SumNaturals(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    return Sum

def main():
    Num = int(input("Enter a Number: "))
    print(SumNaturals(Num))

if __name__ == "__main__":
    main()