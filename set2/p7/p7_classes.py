#Agaton, jhon kurt V.
#IV BSIT B
#December 5 2026

class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Grade must be 0-100.")

    def update_info(self, new_name, new_age):
        self.name = new_name
        self.age = new_age
        print("Student information updated!")

    def display_info(self):
        print("--------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.get_grade())

#Create the Subject class 
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)

#Create the Section class 
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\nSECTION:", self.section_name)
        print("STUDENT LIST")

        for student in self.students:
            student.display_info()

# Create Subject objects
subject1 = Subject("ELEC 4", "Python Programming")
subject2 = Subject("ELEC 3", "Node.js")

# Display subjects
print("SUBJECT INFORMATION")
subject1.display_subject()
subject2.display_subject()

# Create a Section object
section1 = Section("IV-BSIT B")

# Create three Student objects
student1 = Student("2026-001", "jhon Kurt", 20, 90)
student2 = Student("2026-002", "Justine Barlaan", 21, 85)
student3 = Student("2026-003", "Khurt Calicdan", 19, 95)

# Add students to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Update one student's information
print("\nUPDATING STUDENT INFORMATION")
student2.update_info("Martin Angel", 22)
student2.update_grade(90)

# Display all students
section1.display_students()
