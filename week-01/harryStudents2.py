import csv
students = []

with open("harryStudents.csv") as file:
   reader = csv.reader(file)
   for name,*color in reader:
        students.append({"name": name, "color": color})

for student in sorted(students,key= lambda student : student["color"]):
    print(f"{student['name']} is in {student['color']}")

print(students)