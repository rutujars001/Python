DivisibleByFive = lambda No: True if No % 5 == 0 else False

def main():
    Num = int(input("Enter a Number: "))
    print(DivisibleByFive(Num))

if __name__ == "__main__":
    main()