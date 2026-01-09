def calculate_grade(avg):
    if 90 <= avg <= 100:
        return "S"
    elif 80 <= avg < 90:
        return "A"
    elif 65 <= avg < 80:
        return "B"
    elif 50 <= avg < 65:
        return "C"
    elif 40 <= avg < 50:
        return "D"
    else:
        return "F"


name = input("Enter student name: ")
dept = input("Enter department: ")
sem = input("Enter semester: ")

m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))

avg = (m1 + m2 + m3) / 3
grade = calculate_grade(avg)

print("\n--- Student Report ---")
print("Name:", name)
print("Department:", dept)
print("Semester:", sem)
print("Average Marks:", avg)
print("Grade:", grade)
