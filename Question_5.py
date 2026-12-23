def odd_num(No):

    print("All the odd numbers: ")
    for i in range(1,No+1):
        if(i%2 != 0):
            print(i)

def main():

     A = int(input("enter a number:"))
     odd_num(A)

if __name__ == "__main__":
    main()