def reverse_num(No):

    reverse = 0
    while No!=0:
            digit = No % 10
            reverse = reverse*10 + digit
            No = No//10

    return reverse


def main():
    A =int(input("Enter a number:"))
    
    Ans = reverse_num(A)
    print("reverse of the number:",Ans)

if __name__ =="__main__":
     main()