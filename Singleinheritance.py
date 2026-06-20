class Rectangle:
    def __init__(self, l, b):
        self.length = l
        self.breadth = b
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2 * (self.length + self.breadth)
class Cuboid(Rectangle):
    def __init__(self, l, b, h):
        super().__init__(l, b)
        self.height = h
    def volume(self):
        return self.length * self.breadth * self.height
l = int(input("Enter length: "))
b = int(input("Enter breadth: "))
h = int(input("Enter height: "))
r = Rectangle(l, b)
c = Cuboid(l, b, h)
print("Area of Rectangle =", r.area())
print("Perimeter of Rectangle =", r.perimeter())
print("Volume of Cuboid =", c.volume())