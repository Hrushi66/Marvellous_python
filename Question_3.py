def Add(No1,No2):
    return No1+No2

def Sub(No1,No2):
    return No1-No2

def Mult(No1,No2):
    return No1*No2

def Div(No1,No2):
    return No1/No2

def main():

    
    while True:
        print("Choices 1.Addition 2.Subtraction 3.Multiplication 4.Division 5. Exit")
        choice = int(input("Enter your choice:"))

        if (choice==5):
            print("Exiting")
            return False
        
        A = int(input("enter 1st number:"))
        B = int(input("enter 2nd number:"))
        
        if (choice==1):
            print(Add(A,B))

        elif (choice==2):
            print(Sub(A,B))

        elif (choice==3):
            print(Mult(A,B))

        elif (choice==4):
            print(Div(A,B))
        else:
            print("wrong choice Try again...")

if __name__ == "__main__":
    main()