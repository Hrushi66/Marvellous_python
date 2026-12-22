def Cube(No):
    return No*No*No

def main():
    A = int(input("enter a number:"))
    
    Ans = Cube(A)
    print(Ans)

if __name__ =="__main__":
    main()