from functools import reduce

Product = lambda No1, No2: No1 * No2

def main():

    Data = list()

    Size = int(input("Enter the size of the list: "))

    print("Enter the elements: ")

    for i in range(Size):
        Element = int(input())
        Data.append(Element)

    ReducedProduct = reduce(Product, Data)

    print("The product of list is: ", ReducedProduct)

if __name__ == "__main__":
    main()

