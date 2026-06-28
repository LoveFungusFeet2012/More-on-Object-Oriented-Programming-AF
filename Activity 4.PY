class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        pi = 3.14159
        return pi * self.radius * self.radius

    def perimeter(self):
        pi = 3.14159
        return 2 * pi * self.radius

# Take radius input from user
radius = float(input("Enter the radius of the circle: "))

# Create Circle object
circle = Circle(radius)

# Display results
print("Area of the circle =", circle.area())
print("Perimeter of the circle =", circle.perimeter())