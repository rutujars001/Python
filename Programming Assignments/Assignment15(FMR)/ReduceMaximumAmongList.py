from functools import reduce

Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    MaximumElement = reduce(Maximum, Data)
    print("Maximum Element is: ", MaximumElement)

if __name__ == "__main__":
    main()

