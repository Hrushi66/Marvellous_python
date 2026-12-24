def Perfect_num(No):
    
    Lst = list()
    for i in range(1,No):
        if(No%i==0):
            Lst.append(i)

    Sum = 0
    for i in Lst:
        Sum = Sum+i

    if(Sum==No):
        return True
    else:
        return False

def main():

    A = int(input("enter a number:"))
    Ans = Perfect_num(A)

    if Ans:
        print("Perfect Number...")
    else:
        print("Not Perfect Number...")

if __name__ == "__main__":
    main()