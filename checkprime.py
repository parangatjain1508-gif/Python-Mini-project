def prime(a):
    count=0
    for i in range(1,int(a/2)):
        if(a%i==0):
            count=count+1
    if(count==1):
        print("Prime Number")
    else:
        print("Not a Prime Number")


a=int(input("Enter a number "))

prime(a)