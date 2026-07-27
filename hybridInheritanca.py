# Parent Class
class Person:
    def show_person(self):
        print("I am a Person")


# Single Inheritance
class Employee(Person):
    def show_employee(self):
        print("I am an Employee")


# Hierarchical Inheritance
class Student(Person):
    def show_student(self):
        print("I am a Student")


# Multiple Inheritance
class WorkingStudent(Employee, Student):
    def show_working_student(self):
        print("I am a Working Student")


# Create Object
obj = WorkingStudent()

obj.show_person()
obj.show_employee()
obj.show_student()
obj.show_working_student()