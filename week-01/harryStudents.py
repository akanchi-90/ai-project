students = []

with open("harryStudents.csv") as file:
    for line in file:
        name,color = line.rstrip().split(",")
        student = {"name" : name,"color" : color}
        students.append(student)

for student in sorted(students,key= lambda test : student["name"]):
    print(f"{student['name']} is in {student['color']}")