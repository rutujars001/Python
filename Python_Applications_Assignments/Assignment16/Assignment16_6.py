def CheckNumber(No):
    if No == 0:
        print("Zero")
    elif(No > 0):
        print("Positive Number")
    else:
        print("Negative Number")

def main():
    Num = int(input("Enter a number: "))
    CheckNumber(Num)

if __name__ == "__main__":
    main()