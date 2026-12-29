def NameLength(Name):
    return len(Name)

def main():
    Name = input("Enter a Name: ")
    Length = NameLength(Name)
    print("Length of the name is: ", Length)

if __name__ == "__main__":
    main()