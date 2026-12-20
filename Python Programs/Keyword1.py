
def Display(Name, Marks, Age):
    print("Student's name: ", Name)
    print("Student's marks: ", Marks)
    print("Student's age: ", Age)

def main():
    Display(34, "Rahul", 78.90) #positinal argument call
    Display(Age = 34, Name = "Rahul", Marks = 78.90)
    #Display(Name = "Pooja", Age = 32, 90.89) -> Not allowed

# if positional arguments are thre, you have to maintain the order of passing the parameters
# if keyword arguments are there, thre is no need to maintain the order of the arguments, but need to use the keywords of the particular variable
# to use the keyword arguments user must know the variable names(parameters) of the functions

if __name__ == "__main__":
    main()