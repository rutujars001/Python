import sys

def main():
    #sys.argv[0] -> takes the file name

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 + No2

    print("Addition is: ", Ans)

if __name__ == "__main__":
    main()