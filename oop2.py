class Shape:
    def area(self):
        pass
class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        result = self.side * self.side
        return result
class Triangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        result = .5 * self.width * self.height
        return result
square = Square(5)
triangle = Triangle(5, 4)

shapes = [square, triangle]
for shape in shapes:
    print(f"Area of {shape.__class__.__name__} is: {shape.area()}")
#or
class Shape:
    def area(self):
        pass
class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        result = self.side * self.side
        print(f"Square area: {result}")
class Triangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        result = .5 * self.width * self.height
        print(f"Triangle area: {result}")
square = Square(5)
triangle = Triangle(5, 4)

shapes = [square, triangle]
for shape in shapes:
    shape.area()
