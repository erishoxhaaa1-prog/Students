students = {}

def add_student():
    name = input("Enter student name: ")
    
    if name not in students:
        students[name] = []
        print("Student added successfully!")
    else:
        print("Student already exists.")

def add_grade():
    name = input("Enter student name: ")
    
    if name in students:
        grade = float(input("Enter grade: "))
        students[name].append(grade)
        print("Grade added!")
    else:
        print("Student not found.")

def show_students():
    for name, grades in students.items():
        if grades:
            average = sum(grades) / len(grades)
            print(f"{name} - Grades: {grades} - Average: {average:.2f}")
        else:
            print(f"{name} - No grades yet")

while True:
    print("\n1. Add Student")
    print("2. Add Grade")
    print("3. Show Students")
    print("4. Exit")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        add_grade()
    elif choice == "3":
        show_students()
    elif choice == "4":
        break
    else:
        print("Invalid option.")