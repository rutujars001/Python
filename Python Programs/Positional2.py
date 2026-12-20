#Positional Arguments
#if the language is dynamically typed language then the funtions are by default generic

def Display(Name, Marks, Age):
    print("Student's name: ", Name)
    print("Student's marks: ", Marks)
    print("Student's age: ", Age)

def main():
    Display(34, "Rahul", 78.90)


if __name__ == "__main__":
    main()