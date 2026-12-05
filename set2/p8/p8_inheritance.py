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

# Create objects
person1 = Person("Juan Dela Cruz", 25)

student1 = Student(
    "Maria Santos", 20, "2026-001", "BS Information Technology"
)

teacher1 = Teacher(
    "Pedro Garcia", 35, "Python Programming", "T-001"
)

# Store different objects in one list
people = [person1, student1, teacher1]

# Demonstrate Polymorphism
print("===== PERSON INTRODUCTIONS =====")

for person in people:
    person.introduce()
    print()





# Explanation:
# Inheritance is demonstrated because Student and Teacher inherit
# the common attributes and methods from the Person parent class.
# Polymorphism is demonstrated because different objects are stored
# in one list and use the same introduce() method.
# Each class provides its own version of the introduce() method,
# producing different outputs depending on the object.
