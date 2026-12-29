def IsPrime(No):
    count = 1

    for i in range(2, No+1):
        if No % i == 0:
            count = count + 1

        if count > 2:
            return False

    return True

def main():
    Num = int(input("Enter a number: "))
    if (IsPrime(Num)):
        print("It is Prime Number")
    else:
        print("It is not Prime Number")

if __name__ == "__main__":
    main()