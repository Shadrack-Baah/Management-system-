class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def enroll_course(self, course):  
        print(self.name, "enrolled in", course)

    def display_info(self):
        super().display_info()
        print("Student ID:", self.student_id)


class Lecturer(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age)
        self.employee_id = employee_id

    def teach_course(self, course):
        print(self.name, "teaches", course)

    def display_info(self):
        super().display_info()
        print("Employee ID:", self.employee_id)


s1 = Student("Ama", 20, "S001")
l1 = Lecturer("Dr. Kwame", 45, "E101")

s1.display_info()
s1.enroll_course("MNG 164")  # calling method

print()

l1.display_info()
l1.teach_course("MNG 164")