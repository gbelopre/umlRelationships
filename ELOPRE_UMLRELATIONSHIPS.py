

class Teacher:
    def teach(self):
        print("The teacher is teaching.")

class Student:
    def learn(self):
        print("The student is learning.")

teacher = Teacher()
student = Student()
student.teacher = teacher
student.teacher.teach()


class Student:
    def __init__(self, name):
        self.name = name

class Classroom:
    def __init__(self, student):
        self.student = student

student1 = Student("Kiara")
classroom = Classroom(student1)
print(classroom.student.name)


class Room:
    def __init__(self):
        print("Room created.")

class House:
    def __init__(self):
        self.room = Room()

house = House()


class Animal:
    def eat(self):
        print("The animal is eating.")

class Dog(Animal):
    def bark(self):
        print("The dog is barking.")

dog = Dog()
dog.eat()
dog.bark()


class Calculator:
    def add(self, a, b):
        return a + b

class Student:
    def solve(self, calculator):
        return calculator.add(5, 3)

calc = Calculator()
student = Student()
print(student.solve(calc))
