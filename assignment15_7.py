max_length = lambda A : A if (len(A)>5) else None

def main():

    Data = list()
    Values = int(input("Enter how many elements you want to enter:"))

    for i in range(Values):
        Elements=(input((f"Enter {i+1} element:")))
        Data.append(Elements)

    Fdata = list(filter(max_length,Data))

    if(Fdata==[]):   # empty list []
        print("Not any element's having legth greater than 5")
    else:
        print("string which has length Greater than 5",Fdata)

if __name__ == "__main__":
    main()       

