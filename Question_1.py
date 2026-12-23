def Table(No):

    for i in range(1,11):
        print(f"{No} * {i} =", No*i)

def main():
    A = int(input("enter a number:"))

    Table(A)

if __name__ == "__main__":
    main()