from functools import reduce
Product = lambda A,B : A*B

def main():

    Data = list()
    Values = int(input("Enter how many elements you want to enter:"))

    for i in range(Values):
        Elements=int(input((f"Enter {i+1} element:")))
        Data.append(Elements)

    Fdata = reduce(Product,Data)
    print("Product of all elements:",Fdata)

if __name__ == "__main__":
    main()     