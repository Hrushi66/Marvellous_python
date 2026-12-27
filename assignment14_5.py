Checkeven = lambda No : No%2==0

def main():

    A = int(input("Enter a number:"))
    Ans = Checkeven(A)

    if Ans == True:
        print(f"{A} is even number")
    else:
        print(f"{A} is odd number")

if __name__ == "__main__":
    main()