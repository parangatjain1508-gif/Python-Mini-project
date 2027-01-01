def largest(a,b,c):
    if((a>b) and (b>c)):
        print("Greatest number = ",a)
    elif((b>c) and (b>a)):
        print("Largest number = ",b)
    else:
        print("Largest number = ",c)




a=int(input("Enter a number :"))
b=int(input("Enter a number :"))
c=int(input("Enter a number :"))

largest(a,b,c)