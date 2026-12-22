def Divisible(No):
    if(No % 3 == 0 and No % 5 == 0):
        return True
    else:
        return False

def main():
    Num = int(input("Enter a number: "))
    if(Divisible(Num)):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()

