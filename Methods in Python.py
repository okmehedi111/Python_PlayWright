#exercise-1
"""Exercise 1 – Instance method
Create a class called Employee.
Use __init__() to initialize:
- name
- designation
Create a method called display() that prints both attributes.
Create two employee objects and call display() for each"""
class Employee :
    def __init__(self,name,designation):
        self.name = name
        self.designation = designation
    def display(self):
        print(self.name,self.designation)
ob1 = Employee("Lucy","tester")
ob1.display()
ob2 = Employee("Lucky","devloper")
ob2.display()
"""Exercise 2 – Static method
Create a class called Calculator.
Create a static method called multiply(a, b) that returns the multiplication result.
Call it using the class name."""
class Calculator:
    @staticmethod
    def multiply(a,b):
        return a*b
print(Calculator.multiply(2,3))
"""Exercise 4 – Parent method
Create a parent class called TestCase with a method execute().
Create a child class called LoginTest.
Override execute() in the child class and call the parent's method using super()."""
class TestCases():
    def execute(self):
        print("parent execute")
class LoginTest(TestCases):
    def execute(self):
        super().execute()
        print("child execute")
obj = LoginTest()
obj.execute()
"""Exercise 5 – *args
Create a function called run_tests(*args).
Pass five test case IDs and print each one using a loop."""
def run_tests(*args):
    for test_id in args:
        print(f"Running: {test_id}")
run_tests("TC01","TC02","TC03","TC04","TC05")

"""Exercise 6 – **kwargs
Create a function called test_details(**kwargs).
Pass these details:
- test_id = TC001
- status = Passed
- browser = Chrome
Print all keys and values using a loop."""
def test_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
test_details(test_id="TC001", status="Passed", browser="Chrome")
test_details(test_id="TC002", status="Passed", browser="Chrome")
test_details(test_id="TC003", status="Passed", browser="Chrome")

