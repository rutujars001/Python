def DisplayReverese(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Num = int(input("Enter a number: "))
    DisplayReverese(Num)

if __name__ == "__main__":
    main()