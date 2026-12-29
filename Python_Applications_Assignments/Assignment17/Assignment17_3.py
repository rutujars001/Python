def Factorial(No):
    fact = 1

    for i in range(2, No+1):
        fact = fact * i

    return fact

def main():
    Num = int(input("Enter a number: "))

    Fact = Factorial(Num)
    print("Factorial is: ", Factorial(Num))


if __name__ == "__main__":
    main()