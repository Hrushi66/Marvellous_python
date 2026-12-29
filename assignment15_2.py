Even_num = lambda No : No%2 == 0

def main():
    Data = list()

    Elements = int(input("Enter how many numbers you want to enter:"))

    for i in range(Elements):
        values = int(input((f"Enter {i+1} element: ")))
        Data.append(values)

    Fdata = list(filter(Even_num,Data))
    print("Even Numbers from the list:",Fdata)

if __name__ == "__main__":
    main()
