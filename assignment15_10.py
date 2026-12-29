Even_num = lambda A : A%2==0

def main():

    Data = list()
    Values = int(input("Enter how many elements you want to enter:"))

    for i in range(Values):
        Elements=int(input((f"Enter {i+1} element:")))
        Data.append(Elements)

    Fdata = list(filter(Even_num,Data))
    print("count of even numbers in list:",len(Fdata))

if __name__ == "__main__":
    main()     