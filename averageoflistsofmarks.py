def average(marks):
    total=0

    for i in marks:
        total=total+i

    average=total/len(marks)
    return average



n = int(input("Enter number of students :"))

marks=[]

for i in range(n):
    mark=float(input("Enter marks :"))
    marks.append(mark)

avg=average(marks)

print("Average marks :",avg)