from functools import reduce
min_num = lambda A,B : A if A<B else B

def main():
    Data = list()

    Elements = int(input("Enter how many numbers you want to enter:"))

    for i in range(Elements):
        values = int(input((f"Enter {i+1} element: ")))
        Data.append(values)

    Rdata = reduce(min_num,Data)
    print("Minimum element is :",Rdata)

if __name__ == "__main__":
    main()    


    