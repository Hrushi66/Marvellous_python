def Factor(No):

    print("Factors of given number are:")
    for i in range(1,No+1):
        if(No%i == 0):
            print(i)

def main():

    A = int(input("enter a number:"))
    Factor(A)

if __name__ == "__main__":
    main()
