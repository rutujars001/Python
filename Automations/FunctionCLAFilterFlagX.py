import sys

def main():

    if(len(sys.argv) == 1):
        print("Unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script")
        return

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):

            print("For Division enter 2 numbers seperated by space.")
            print(f"Example: python {sys.argv[0]} 21 7")

            return

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):

            print(f"Example: python {sys.argv[0]} 21 7")
            print("First argument: any integer")
            print("Second argument: any integer")

            return
        
        else:
            print("Invalid flag: use either --h or --u")
            return
    

    if(len(sys.argv) != 3):
        print("Invalid Number of Arguments")
        return

    print("-"*41)
    print("----- Marvellous Automations System -----")
    print("-"*41)

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is: ", Ans)

    print("-"*41)
    print("--------------- Thank You ---------------")
    print("-"*41)

if __name__ == "__main__":
    main()