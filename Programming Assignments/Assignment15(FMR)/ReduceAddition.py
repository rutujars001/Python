from functools import reduce

def Addition(No1, No2):
    return No1 + No2

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    AdditionList = reduce(Addition, Data)
    
    print(AdditionList)

if __name__ == "__main__":
    main()