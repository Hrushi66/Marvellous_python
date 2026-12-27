Maxnumber = lambda No1,No2 : No1>No2

def main():

    A = int(input("Enter first number:"))
    B = int(input("enter second number:"))
    Ans = Maxnumber(A,B)

    if (Ans==True):
        print(f"{A} is greater than {B}")
    elif (A==B):
        print(f"{A} is equals to {B}")
    else:
        print(f"{B} is greater than {A}")

if __name__ == "__main__":
    main()

