IsEven = lambda No: True if No % 2 == 0 else False

def main():
    Num = int(input("Enter a Number: "))
    print(IsEven(Num))

if __name__ == "__main__":
    main()