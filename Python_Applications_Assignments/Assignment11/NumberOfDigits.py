def NumberOfDigits(No):
    count = 0
    while(No != 0):
        count = count + 1
        No = No // 10
    return count

def main():
    Num = int(input("Enter a Number: "))
    print("The Count of Digits in the given Number is: ", NumberOfDigits(Num))

if __name__ == "__main__":
    main()