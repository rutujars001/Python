def Area(Radius):
    return 3.14 * Radius * Radius

def main():
    Radius = float(input("Enter the Radius of the Circle: "))
    print("Area of the Circle is: ", Area(Radius))

if __name__ == "__main__":
    main()