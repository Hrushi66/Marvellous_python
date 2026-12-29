from functools import reduce
max_num = lambda A,B : A if A>B else B

def main():
    Data = list()

    Elements = int(input("Enter how many numbers you want to enter:"))

    for i in range(Elements):
        values = int(input((f"Enter {i+1} element: ")))
        Data.append(values)

    Rdata = reduce(max_num,Data)
    print("Maximum element is :",Rdata)

if __name__ == "__main__":
    main()    


    