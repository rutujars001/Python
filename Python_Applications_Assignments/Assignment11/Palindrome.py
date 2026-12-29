def CheckPalindrome(No):

    if(No == No [::-1]):
        return True
    else:
        return False


def main():
    Num = input("Enter a Number: ")
    if(CheckPalindrome(Num)):
        print("The Given Number is a Palindrome")
    else:
        print("The Given Number is not a Palindrome")

if __name__ == "__main__":
    main()