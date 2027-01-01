s=input("Enter a string :")
ch=input("Enter a character to search :")

count =0
for i in s :
    if(i==ch):
        count = count +1

print("Frequency =",count)