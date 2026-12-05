import math
class vec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return vec2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar):
        return vec2(self.x / scalar, self.y / scalar)

    def __repr__(self):
        return f"vec2({self.x}, {self.y})"
    def rotate(self,alfa):
        x=math.cos(alfa)*self.x-math.sin(alfa)*self.y
        y=math.sin(alfa)*self.x+math.cos(alfa)*self.y
        self.x=x
        self.y=y

def length(vec):
    return (vec.x**2 + vec.y**2)**0.5

def normalize(vec):
    l = length(vec)
    if l == 0:
        return vec2(0, 0)
    return vec / l
def dot(vec, other):
    return vec.x * other.x + vec.y * other.y