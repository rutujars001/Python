def Area(Length, Width):
    return Length * Width

def main():
    Length = float(input("Enter the Length of the Rectangle: "))
    Width = float(input("Enter the Width of the Rectangle: "))

    print("Area of the Rectangle is: ", Area(Length, Width))
    

if __name__ == "__main__":
    main()

