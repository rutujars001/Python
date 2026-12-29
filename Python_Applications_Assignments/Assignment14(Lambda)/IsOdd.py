IsOdd = lambda No: True if No % 2 != 0 else False

def main():
    Num = int(input("Enter a number: "))
    print(IsOdd(Num))

if __name__ == "__main__":
    main()