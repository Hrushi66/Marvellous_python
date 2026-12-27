def Maxnumber(No1, No2, No3):
  
  if No1 >= No2 and No1 >= No3:
    return No1
  elif No2 >= No3:
    return No2
  else:
    return No3


def main():
  A = int(input("enter a first number :"))
  B = int(input("enter a second number :"))
  C = int(input("enter a third number :")) 

  Ans = Maxnumber(A, B, C)
  print("Maximum number is:", Ans)


if __name__ == "__main__":
  main()
