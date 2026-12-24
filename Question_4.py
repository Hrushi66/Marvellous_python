def Binary_num(No):
    binary = ""

    if No == 0:
        binary = "0"
        return binary
    
    else:
        while No!=0:
            binary = str(No%2) + binary
            No = No//2

        return binary

def main():
    
    A = int(input("enter a number:"))
    Ans = Binary_num(A)

    print("Binary Equivalent:",Ans)

if __name__ =="__main__":
    main()