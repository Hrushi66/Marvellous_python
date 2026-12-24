def Sum_digit(No):
    Result = No
    Sum = 0
    
    while Result != 0:
        mod = Result%10
        Result = Result//10
        Sum = Sum+mod

    return Sum

def main():

    A = int(input("enter number:"))

    Ans = Sum_digit(A)
    print("sum of digits:",Ans)

if __name__ == "__main__":
    main()
        

