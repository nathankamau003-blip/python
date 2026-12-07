students= []
def register_students():
    name= input("Enter name of student:")
    age= int(input("Enter age of student:"))
    course=input("Enter course:")

    student= {
        "name": name,
        "age":age,
        "course": course
    }
    students.append(student)
    print("Student registration successfull!")
    
def display_students():
        if len(students) == 0:
            print("No student registered yet.")