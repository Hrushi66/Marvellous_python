def Fact_num(No):

    if No == 0 or No == 1:
        return 1
    
    Result = 1
    
    for i in range(No,0,-1):
        Result = Result * i

    return Result

def main():
    A = int(input("enter a number:"))

    Ans=Fact_num(A)

    if Ans==1:
        print("Factoria of given number is:",Ans)
    else:
        print("Factoria of given number is:",Ans)   

if __name__ == "__main__":
    main()