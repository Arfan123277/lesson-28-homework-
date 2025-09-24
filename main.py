class Circle:
    def __init__(self, r):
        self.radius = r
        print("Circle created with radius:", self.radius)

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

    def __del__(self):
        print("Circle deleted")

def create_object():
    print("Making Circle object...")
    obj = Circle(5)   # radius = 5
    print("Area =", obj.area())
    print("Perimeter =", obj.perimeter())
    print("Function end")
    return obj

print("Calling create_object()...")
obj = create_object()
print("Program end")
