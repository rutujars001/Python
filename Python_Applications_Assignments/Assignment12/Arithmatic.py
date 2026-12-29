def Addition(No1, No2):
    return No1 + No2

def Subtraction(No1, No2):
    return No1 - No2

def Multiplication(No1, No2):
    return No1 * No2

def Division(No1, No2):
    return No1 / No2


def main():
    Num1 = int(input("Enter the First Number: "))
    Num2  = int(input("Enter the Second Number: "))

    print("The Addition of Two Number is: ", Addition(Num1, Num2))
    
    print("The Subtraction of Two Number is: ", Subtraction(Num1, Num2))
    
    print("The Multiplication of Two Number is: ", Multiplication(Num1, Num2))
    
    print("The Division of Two Number is: ", Division(Num1, Num2))

if __name__ == "__main__":
    main()
