import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius


# User input
r = float(input("Enter radius of the circle: "))

# Object creation
c = Circle(r)

# Output
print("Area of Circle:", c.area())
print("Perimeter of Circle:", c.perimeter())