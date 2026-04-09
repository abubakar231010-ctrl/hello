class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_info(self):
        print(f"Name: {self.name} Age: {self.age} years old.")

class student(person):
    school = "ABC School"
    def __init__(self, name, age, roll, class_name, marks):
        super().__init__(name, age)
        self.roll = roll
        self.class_name = class_name
        self.__marks = marks
    
    def show_info(self):
        super().show_info()
        print(f"School: {self.school} Class: {self.class_name} Roll: {self.roll}")
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Please enter valid marks between 0 and 100")
            
    def __del__(self):
        print(f"Student {self.name} is deleted.")

class teacher(person):
    def __init__(self, name, age, emp_id, subject):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.subject = subject
        
    def show_info(self):
        super().show_info()
        print(f"Employee ID: {self.emp_id} Subject: {self.subject}")

class admin(teacher):
    def __init__(self, name, age, emp_id, subject, password):
        super().__init__(name, age, emp_id, subject)
        self.password = password
        
    def show_info(self):
        super().show_info()
        
    def add_student(self, student_list, student):
        student_list.append(student)
        print(f"Student {student.name} added.")
        
    def remove_student(self, student_list, roll, class_name):
        for s in student_list:
            if s.roll == roll and s.class_name == class_name:
                student_list.remove(s)
                print(f"Student {s.name} removed.")
                return
        print("Student not found.")
        
    def update_student_marks(self, student_list, roll, class_name, marks):
        for student in student_list:
            if student.roll == roll and student.class_name == class_name:
                student.set_marks(marks)
                print(f"Marks for {student.name} updated to {marks}.")
                return
        print("Student not found.")
class Student:
    def __init__(self, name, age, roll, class_name, marks):
        self.name = name
        self.age = age
        self.roll = roll
        self.class_name = class_name
        self.marks = marks

class AdminActions:
    def add_student(self, student_list, student_obj):
        student_list.append(student_obj)
        print("Student added successfully!")

    def remove_student(self, student_list, roll, class_name):
        for s in student_list:
            if s.roll == roll and s.class_name == class_name:
                student_list.remove(s)
                print("Student removed.")
                return
        print("Student not found.")

    def update_student_marks(self, student_list, roll, class_name, new_marks):
        for s in student_list:
            if s.roll == roll and s.class_name == class_name:
                s.marks = new_marks
                print("Marks updated.")
                return
        print("Student not found.")

# Initializing objects and list
admins = AdminActions()
student_list = []

def main_admin():
    while True:
        print("\nAdmin Menu:")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Update Student Marks")
        print("4. View All Students")
        print("5. Logout")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            roll = input("Enter student roll number: ")
            class_name = input("Enter student class name: ")
            marks = int(input("Enter student marks: "))
            
            new_student = Student(name, age, roll, class_name, marks)
            admins.add_student(student_list, new_student)

        elif choice == '2':
            roll = input("Enter student roll number to remove: ")
            class_name = input("Enter student class name to remove: ")
            admins.remove_student(student_list, roll, class_name)

        elif choice == '3':
            roll = input("Enter student roll number to update marks: ")
            class_name = input("Enter student class name to update marks: ")
            marks = int(input("Enter new marks: "))
            admins.update_student_marks(student_list, roll, class_name, marks)

        elif choice == '4':
            if not student_list:
                print("No students found.")
            else:
                for s in student_list:
                    print(f"Name: {s.name} | Roll: {s.roll} | Class: {s.class_name} | Marks: {s.marks}")

        elif choice == '5':
            print("Logging out...")
            break
        else:
            print("Invalid choice, please try again.")


def main_admin():
    pass # Placeholder for the collapsed function logic

# main program
print("-------Welcome to the School Management System-------")
print("-------Admin Login-------")

student_list = []
admins = admin("A", 35, "A001", "Math", "a")

# admin login
for i in range(3):
    username = input("Enter admin name: ")
    password = input("Enter password: ")
    
    if admins.name == username and admins.password == password:
        print("Login successful.")
        main_admin()
        break
    else:
        print("Invalid credentials. Try again.")



