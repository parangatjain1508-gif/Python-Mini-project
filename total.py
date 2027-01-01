marks = []

for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)

total = 0

for mark in marks:
    total = total + mark

average = total / 5

highest = marks[0]
lowest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark

    if mark < lowest:
        lowest = mark

print("Total Marks =", total)
print("Average Marks =", average)
print("Highest Marks =", highest)
print("Lowest Marks =", lowest)