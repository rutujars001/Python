def Add(No1, No2):
    return No1 + No2

def main():
    Num1 = int(input("Enter first number: "))
    Num2 = int(input("Enter second number: "))

    Ans = Add(Num1, Num2)
    print("Addition is: ", Ans)

if __name__ == "__main__":
    main()