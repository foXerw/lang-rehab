from dataclasses import dataclass
import math

@dataclass
class Point:
    x: int
    y: int
    def distance_to(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)

if __name__ == '__main__': print(Point(0,0).distance_to(Point(3,4)))
