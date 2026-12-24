def prime(No):

    if(No == 1 or No==0):
        print("Number is not prime")
        return 

    if No == 2:
        print("Number is prime")
        return 

    value = 0
    for i in range(2,No):
        if(No%i == 0):
            value = value+1

    if(value>0):
        print("Number is not prime")
    else:
        print("Number is prime")

def main():
    A = int(input("Enter a number:"))
    prime(A)

if __name__ == "__main__":
    main()

