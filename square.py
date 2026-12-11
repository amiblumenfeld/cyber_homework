class Square:
    def __init__(self, side: int):
        self.side = side

    def get_area (self):
        area_square = self.side * self.side
        self.area_square = area_square
        return area_square

    def __add__(self, other):
            return self.area_square + other.area_rec
    
class Rectangle:
    def __init__(self, value1: int, value2: int):
        self.value1 = value1
        self.value2 = value2
    
    def get_area (self):
        area_rec = self.value1 * self.value2
        self.area_rec = area_rec
        return area_rec
    
    

if __name__ == "__main__":
    s = Square(5)
    r = Rectangle(8, 2)

    print(f"square area = {s.get_area()}")
    print(f"rectangle area = {r.get_area()}")

    print(f"aggregated area is: {s+r}")
