def CheckPrime(No):
    if (No == 1 or No == 2):
        return False
    count = 0
    for i in range (1, No):
        if (No % i == 0):
            count = count+1

    if(count > 2):
        return False
    else:
        return True
        

def main():
    Num = int(input("Enter a Number to check whether it's a prime or not: "))
    if(CheckPrime(Num)):
        print("The Given Number is a Prime Number.")
    else:
        print("The Given Number is not a Prime Number.")

if __name__ == "__main__":
    main()