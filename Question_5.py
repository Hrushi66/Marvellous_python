def palindrome(No):

    reverse = 0

    while No!=0:
        digit = No%10
        reverse = reverse*10 + digit
        No = No//10

    return reverse

def main():

    A = int(input("Enter a number:"))

    Ans = palindrome(A)

    if Ans == A:
        print(f"{A} is palidrome number...")
    else:
        print(f"{A} is not palindrome number...")

if __name__ == "__main__":
    main()