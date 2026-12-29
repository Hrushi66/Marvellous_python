Square = lambda No : No**2

def main():
    Data = list()

    Elements = int(input("Enter how many numbers you want to enter:"))

    for i in range(Elements):
        values = int(input((f"Enter {i+1} element: ")))
        Data.append(values)

    Mdata = list(map(Square,Data))
    print("Square of elements:",Mdata)

if __name__ == '__main__':
    main()
        