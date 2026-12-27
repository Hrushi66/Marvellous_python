Divisible = lambda No:No%5==0

def main():

    A = int(input("Enter a number:"))
    Ans = Divisible(A)

    if Ans==True:
        print(f"{A} is divisible by 5")
    else:
        print(f"{A} is Not divisible by 5")

if __name__ =="__main__":
    main()