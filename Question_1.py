def Rectangle(Len,Wid):
    return Len*Wid

def main():

    Length = int(input("enter Length:"))
    Width = int(input("enter Width:"))

    Ans = Rectangle(Length,Width)
    print("Area of Rectangle is :",Ans)

if __name__ =="__main__":
    main()
