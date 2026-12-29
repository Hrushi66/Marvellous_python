from functools import reduce

Add = lambda No1,No2 : No1+No2

def main():
    Data = list()

    Elements = int(input("Enter how many numbers you want to enter:"))

    for i in range(Elements):
        values = int(input((f"Enter {i+1} element: ")))
        Data.append(values)

    Rdata = reduce(Add,Data)
    print("Summation of elements:",Rdata)

if __name__ == "__main__":
    main()