def ChkGreater(No1,No2):
    return No1 > No2

def main():
    A = 10
    B = 20

    Result = ChkGreater(A,B)

    if Result == True:
        print(f"{A} is Greater...")
    else:
        print(f"{B} is Greater...")

if __name__ =="__main__":
    main()