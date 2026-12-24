def digit_count(No):

    Result = No
    Counter =0
    
    while Result!=0:
        Result = Result//10
        Counter = Counter+1

    return Counter

def main():

    A = int(input("enter a number:"))
    Ans = digit_count()
    print(Ans)