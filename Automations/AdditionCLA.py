import sys

def main():
    #sys.argv[0] -> takes the file name

    No1 = sys.argv[1]
    No2 = sys.argv[2]

    Ans = No1 + No2 # Concatination

    print("Addition is: ", Ans)

if __name__ == "__main__":
    main()