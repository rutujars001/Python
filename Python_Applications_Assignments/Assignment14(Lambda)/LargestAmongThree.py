Largest = lambda No1, No2, No3: No1 if (No1 > No2 and No1 > No3) else(No2 if No2 > No1 and No2 > No3 else No3)

def main():
    Num1 = int(input("Enter the first number: "))
    Num2 = int(input("Enter the second number: "))
    Num3 = int(input("Enter the third number: "))
    print(Largest(Num1, Num2, Num3))

if __name__ == "__main__":
    main()