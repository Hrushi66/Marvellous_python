def Natural_sum(No):
    sum = 0
    for i in range(No+1):
        sum = sum + 1

    return sum

def main():
    A = int(input("enter a  number:"))

    Ans = Natural_sum(A)
    print(f"sum of Natural numbers upto {A} is :",Ans)

if __name__ == "__main__":
    main