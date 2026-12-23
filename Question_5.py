def Divisible(No):
    if(No%3 == 0):
        if(No%5 ==0):
            return True
    else:
        return False

def main():
    A = int(input("enter a number:"))
    Ans = Divisible(A)

    if Ans == True:
        print(F"{A} is divisible by 3 and 5")
    else:
        print(f"{A} is not divisible by 3 and 5")

if __name__ == "__main__":
    main()