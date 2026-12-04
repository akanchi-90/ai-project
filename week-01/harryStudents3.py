import csv
students = []

with open("harryStudents.csv") as file:
   reader = csv.DictReader(file)
   for row in reader:
        students.append({"name": row["name"], "color": row["color"]})

for student in sorted(students,key= lambda student : student["color"]):
    print(f"{student['name']} is in {student['color']}")

print(students)