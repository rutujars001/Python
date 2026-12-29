def ReverseNumber(No):

    Reverse = 0

    while(No != 0):
        Reverse = (Reverse * 10) + (No % 10)
        No = No // 10

    return Reverse

def main():
    Num = int(input("Enter a Number: "))
    print("The Reverse Number is: ", ReverseNumber(Num))

if __name__ == "__main__":
    main()