def SumCube(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + (i**3)

    return Sum

def main():

    print(SumCube(50000000))

if __name__ == "__main__":
    main()