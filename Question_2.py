def Circle(rad,pi=3.14):
    Area = pi*rad*rad
    return Area
def main():

    radius = int(input("enter the radius of the circle:"))
    Ans = Circle(radius)
    print("Area of Circle is :",Ans)

if __name__ =="__main__":
    main()
