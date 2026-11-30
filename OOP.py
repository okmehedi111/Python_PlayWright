from abc import ABC, abstractclassmethod
#1
class student:
    def __init__(self, roll, gpa):
        self.roll = roll
        self.gpa = gpa
    def display(self):
        print(f"Roll: {self.roll}, GPA: {self.gpa}")

rohim = student(101, 3.75)
rohim.display()
korim = student(102, 3.50)
korim.display()
#2
class Triangle:

    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        print(f"Area: {0.5 * self.base * self.height}")
T1 = Triangle(10,20)
T1.area()
T2 = Triangle(20,30)
T2.area()
#3- Inheritance
class phone:                #parent class, super class, base class
    def call(self):
        print("You can call me")
    def message(self):
        print("You can text me")
class samsung(phone):       #child class, sub class, derive class
    def photo(self):
        print("You can take photo")
p = samsung()
p.call()
p.message()
p.photo()
#4 overwriding
class phone:
    def __init__(self):
        print("You can call me")
class samsung(phone):
    def __init__(self):
        super().__init__()
        print("You can take photo")
s = samsung()
#exersise
class shape():
    def __init__(self,dim1,dim2):
        self.dim1 = dim1
        self.dim2 = dim2
    @abstractclassmethod
    def area(self):
        pass
class triangle(shape):
    def area(self):
        area = .5 * self.dim1 * self.dim2
        print(f"Area of Triangle:",area)
class Rectangle(shape):
    def area(self):
        area = self.dim1 * self.dim2
        print(f"Area of Rectangle:",area)
t1 = triangle(10,20)
t1.area()
r1 = Rectangle(10,20)
r1.area()

