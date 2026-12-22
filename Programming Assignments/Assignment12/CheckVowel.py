def CheckVowel(Char):
    VowelList = ['a', 'e', 'i', 'o', 'u', 'A', 'E','I', 'O', 'U']
    if(Char in VowelList):
        return True
    else:
        False

def main():
    Character = input("Enter a Character: ")
    if(CheckVowel(Character)):
        print("The Given Character is an Vowel")
    else:
        print("The Given Character is a Consonent")

if __name__ == "__main__":
    main()

