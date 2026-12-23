def even_num(No):

    print("All the even numbers:")
    for i in range(1,No+1):
        if(i%2 == 0):
            print(i)

def main():
    
    A = int(input("enter a number:"))

    even_num(A)

if __name__ == "__main__":
    main()