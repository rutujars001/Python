import Arithmatic

def main():
    Num1 = int(input("Enter the first number: "))
    Num2 = int(input("Enter the second number: "))

    Addition = Arithmatic.Add(Num1, Num2)
    print("Addition is: ", Addition)

    Substraction = Arithmatic.Sub(Num1, Num2)
    print("Substraction is: ", Substraction)

    Multiplication = Arithmatic.Mult(Num1, Num2)
    print("Multiplication is: ", Multiplication)

    Division = Arithmatic.Div(Num1, Num2)
    print("Division is: ", Division)

if __name__ == "__main__":
    main()