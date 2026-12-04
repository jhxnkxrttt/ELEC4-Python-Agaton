#Agaton, jhon kurt V.
#IV BSIT B
#December 4 2026

# P5: Student Information File System

FILE_NAME = "students.txt"


# Load existing student records
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        student = {
                            "id": data[0],
                            "name": data[1],
                            "course": data[2],
                            "average": float(data[3])
                        }
                        students.append(student)

                    except ValueError:
                        print("Warning: Invalid student record skipped.")

    except FileNotFoundError:
        print("No existing records found. Starting with an empty list.")

    return students


# Add a student
def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    if not student_id or "|" in student_id:
        print("Invalid student ID.")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    try:
        average = float(input("Enter General Average: "))

        if not name or not course:
            print("Name and course cannot be empty.")
            return

        if "|" in name or "|" in course:
            print("The | character is not allowed.")
            return

        student = {
            "id": student_id,
            "name": name,
            "course": course,
            "average": average
        }

        with open(FILE_NAME, "a") as file:
            file.write(
                f"{student_id}|{name}|{course}|{average}\n"
            )

        students.append(student)
        print("Student record saved successfully!")

    except ValueError:
        print("Invalid input! Average must be a number.")


# Display all students
def display_students(students):
    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print("---------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])


# Search student by ID
def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


# Update student information
def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("Leave a field blank to keep its current value.")

            name = input("Enter New Full Name: ").strip()
            course = input("Enter New Course/Section: ").strip()
            average_input = input("Enter New General Average: ").strip()

            if name:
                if "|" in name:
                    print("Invalid name.")
                    return
                student["name"] = name

            if course:
                if "|" in course:
                    print("Invalid course/section.")
                    return
                student["course"] = course

            if average_input:
                try:
                    student["average"] = float(average_input)
                except ValueError:
                    print("Invalid average! Please enter a number.")
                    return

            # Save updated records
            with open(FILE_NAME, "w") as file:
                for s in students:
                    file.write(
                        f'{s["id"]}|{s["name"]}|'
                        f'{s["course"]}|{s["average"]}\n'
                    )

            print("Student information updated successfully!")
            return

    print("Student not found.")


# Main program
def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# Run the program
if __name__ == "__main__":
    main()
