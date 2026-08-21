import math


class Triangle:
    def __init__(self):
        self.points = []

    def add_points(self, point):
        self.points.append(point)

    def perimeter(self):
        p1 = self.points[0]
        p2 = self.points[1]
        p3 = self.points[2]
        side1 = math.dist(p1, p2)
        side2 = math.dist(p2, p3)
        side3 = math.dist(p3, p1)

        return side1+side2+side3

    # def is_equal(self,other):
    #     return self.points==other.points

    # after re- naming  the is_equal method doing  Operator Overloading

    def __eq__(self, other):
        return self.points == other.points


t1 = Triangle()
t1.add_points((0, 0))
t1.add_points((0, 3))
t1.add_points((4, 0))
print("t1 perimeter: ", t1.perimeter())

t2 = Triangle()
t2.add_points((1, 2))
t2.add_points((2, 1))
t2.add_points((1, 5))
print("t2 perimeter: ", t2.perimeter())

print("t1==t2: ", t1 == t2)

t3 = Triangle()
t3.add_points((1, 2))
t3.add_points((2, 1))
t3.add_points((1, 5))
print("t3 perimeter: ", t3.perimeter())


# Question 1st
'''print("t1==t3 ", t1==t3)
print("t1.is_equal(t3):", t1.is_equal(t3))
print("t3.is_equal(t1):", t3.is_equal(t1))
'''

# Question 2 after operator overloading
print("t1 == t3:", t1 == t3)
