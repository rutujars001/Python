def Factorial(No):
    Fact = 1
    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact

def main():
    Num = int(input("Enter a Number: "))
    print(Factorial(Num))

if __name__ == "__main__":
    main()