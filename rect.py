class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length + self.width)
    

Rectangle1 = Rectangle(55,44)
Rectangle2 = Rectangle(44,32)

if Rectangle1.area() > Rectangle2.area():
    print("Rectangle 1 is bigger")
elif Rectangle1.area() == Rectangle2.area():
    print("Rectangle1 is equal to Rectangle2")
else:
    print("Rectangle2 is bigger than Rectangle")