Divisible = lambda No : No if No%3==0 and No%5==0 else None

def main():

    Data = list()
    Values = int(input("Enter how many elements you want to enter:"))

    for i in range(Values):
        Elements=int(input((f"Enter {i+1} element:")))
        Data.append(Elements)

    Fdata = list(filter(Divisible,Data))

    if(Fdata==[]):   # empty list []
        print("Not any element divisible by 3 and 5")
    else:
        print("Elements divisible by 3 and 5 are :",Fdata)

if __name__ == "__main__":
    main()     