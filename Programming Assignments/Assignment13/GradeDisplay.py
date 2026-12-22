def Grade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60 and Marks < 75:
        return "First Class"
    elif Marks >= 50 and Marks < 60:
        return "Second Class"
    else:
        return "Fail"

def main():
    Marks = int(input("Enter the Marks: "))
    print("The Grade of Student is: ", Grade(Marks))

if __name__ == "__main__":
    main()