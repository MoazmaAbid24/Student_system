import os

FILE_NAME = "students.txt"

# Function to calculate grade based on average
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "Fail"

# Function to add a student
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    marks = []
    for i in range(1, 4):
        marks.append(int(input(f"Enter marks of subject {i}: ")))

    avg = sum(marks) / 3
    grade = calculate_grade(avg)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "average": avg,
        "grade": grade
    }

    with open(FILE_NAME, "a") as f:
        f.write(str(student) + "\n")

    print("✅ Student added successfully!\n")

# Function to view all students
def view_students():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No records found!")
        return
    
    with open(FILE_NAME, "r") as f:
        lines = f.readlines()
        if not lines:
            print("⚠️ No records found!")
            return
        for line in lines:
            student = eval(line.strip())
            print(f"Name: {student['name']}, Roll No: {student['roll_no']}, "
                  f"Marks: {student['marks']}, Average: {student['average']:.2f}, Grade: {student['grade']}")

# Function to search student by Roll No
def search_student():
    roll_no = input("Enter roll number to search: ")
    found = False

    if not os.path.exists(FILE_NAME):
        print("⚠️ No records found!")
        return

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()
        for line in lines:
            student = eval(line.strip())
            if student["roll_no"] == roll_no:
                print(f"\n✅ Student Found!\nName: {student['name']}, Roll No: {student['roll_no']}, "
                      f"Marks: {student['marks']}, Average: {student['average']:.2f}, Grade: {student['grade']}")
                found = True
                break
    if not found:
        print("❌ Student not found!")

# Main menu
def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("👋 Exiting program...")
            break
        else:
            print("⚠️ Invalid choice! Try again.")

# Run program
if __name__ == "__main__":
    main()
