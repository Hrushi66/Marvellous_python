def Grades(No):
    
    if(No>=75 and No<=100):
        print("Distinction")

    elif(No>=60 and No<75):
        print("First Class")

    elif(No>=50 and No<60):
        print("Secong Class")

    else:
        print("Fail")

def main():

    Marks = int(input("Enter your Marks:"))
    Grades(Marks)

if __name__ == "__main__":
    main()