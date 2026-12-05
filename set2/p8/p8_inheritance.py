#Agaton, jhon kurt V.
#IV BSIT B
#December 5 2026

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi! My name is {self.name} and I am {self.age} years old.")

# Child Class 1
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Method Overriding
    def introduce(self):
        print(f"Hi! I am {self.name}, {self.age} years old.")
        print(f"My Student ID is {self.student_id}.")
        print(f"I am taking {self.course}.")


# Child Class 2
class Teacher(Person):
    def __init__(self, name, age, subject, employee_id):
        super().__init__(name, age)
        self.subject = subject
        self.employee_id = employee_id

    # Method Overriding
    def introduce(self):
        print(f"Hello! I am Teacher {self.name}, {self.age} years old.")
        print(f"I teach {self.subject}.")
        print(f"My Employee ID is {self.employee_id}.")
