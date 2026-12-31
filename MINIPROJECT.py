students=[]

def saving_students():
    with open("students.txt","w") as file:
        for student in students:
            file.write(student["name"]+"|"+str(student["roll"])+"|"+str(student["marks"])+"\n")


def add_student():
    name=input("Enter Student Name :")

    if (name==""):
        print("Please enter Name")
        return 
    try:
        roll=int(input("Enter Roll Number :"))

        if (roll<=0):
            print("Roll Number must be positive")
            return 
    
        for student in students:
            if student["roll"]==roll:
                print("Roll Number already exists")
                return 
    
        marks=float(input("Enter Marks :"))

        if(marks<0 or marks>100):
            print("Enter valid marks")
            return 

    except ValueError:
        print("Please re enter values ")
        return 

    student={
        "name":name,
        "roll":roll,
        "marks":marks
    }

    students.append(student)
    saving_students()
    print("Student added successfully")

def old_students():
    try:
        with open("students.txt","r") as file:
            for line in file:
                name,roll,marks=line.strip().split("|")

                student={
                    "name":name,
                    "roll":int(roll),
                    "marks":float(marks)
                }


                students.append(student)
    except FileNotFoundError:
        pass
    
    
    

def view_students():
    if len(students)==0:
        print("No Student Records found.")
    else:
        print("------STUDENTS------")

        for student in students:
            print("Name :",student["name"])
            print("Roll Number :",student["roll"])
            print("Marks :",student["marks"])


def search_student_by_roll_no():
    try:
        roll=int(input("Enter Roll Number to search "))
    except ValueError:
        print("Enter valid Roll Number ")
        return 

    found=False

    for student in students:
        if(student["roll"]==roll):
            found=True
            print("Name :",student["name"])
            print("Roll Number :",student["roll"])
            print("Marks :",student["marks"])
            break
        
    if(found==False):
        print("Student not found ")

def calculate_average_marks():
    if(len(students)==0):
        print("No student record exist")
        return 

    total=0

    for student in students:
        total=total+student["marks"]

    average=total/len(students)

    print("Average marks :",average)



print("-------------STUDENT MANAGEMENT SYSTEM------------")

old_students()
print("1.Add Student")
print("2.View All Students")
print("3.Search a student by Roll No")
print("4.Calculate Average marks")
print("5.Exit")


while(True):

    try:
        choice=int(input("Enter your choice : "))
    except ValueError:
        print("Choice must be between 1 to 5 ")
        continue 
    
    
    if(choice==1):
        print("Adding Student....")
        add_student()

    elif(choice==2):
        print("Displaying All Student selected")
        view_students()

    elif(choice==3):
        print("Search a Student")
        search_student_by_roll_no()

    elif(choice==4):
        print("Calculating Average Marks")
        calculate_average_marks()

    elif(choice==5):
        print("Exiting program")
        break 

    else:
        print("Invalid choice ! Try Again.")


