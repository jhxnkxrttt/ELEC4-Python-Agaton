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
