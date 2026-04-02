name = input("Enter student name: ")
math = float(input("Enter Math grade: "))
physics = float(input("Enter Physics grade: "))
python = float(input("Enter Python grade: "))

average = (math + physics + python) / 3
if average >= 90:
    letter_grade = "A"
elif average >= 75:
    letter_grade = "B"
elif average >= 60:
    letter_grade = "C"
elif average >= 50:
    letter_grade = "D"
else:
    letter_grade = "F"

has_scholarship = average >= 90 and math >= 70 and physics >= 70 and python >= 70

print('=' * 30)
print(f"Student Name: {name}")
print(f"Math: {math}")
print(f"Physics: {physics}")
print(f"Python: {python}")
print('-' * 30)
print(f"Average: {round(average, 1)}")
print(f"Letter grade: {letter_grade}")
print(f"Scholarship: {has_scholarship}")

grades = [math, physics, python]
subjects = ["Math", "Physics", "Python"]

for i in range(len(grades)):
    grade = grades[i]
    subjects = subjects[i]

    if grade >= 90:
        comment = "Excellent"
    elif grade >= 75:
        comment = "Good"
    elif grade >= 60:
        comment = "Satisfactory"
    else:
        comment = "Fail"

    print(f"{subjects} : {grade} -> {comment}")

print(f"Name uppercase: {name.upper()}")
print(f"Name lowercase: {name.lower()}")
print(f"Name length: {len(name)}")

masked_name = name.replace(name[0], '*', 1)
print(f"Masked name: {masked_name}")