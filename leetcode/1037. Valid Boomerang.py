class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        a, b = points[0]
        c, d = points[1]
        e, f = points[2]
        return (a - c) * (d - f) != (c - e) * (b - d)
