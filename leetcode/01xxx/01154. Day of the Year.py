class Solution:
    def dayOfYear(self, date: str) -> int:
        y = int(date[:4])
        m = int(date[5:7])
        return (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)[m - 1] + int(date[8:]) + (m > 2 and y % 4 == 0 and (y % 100 != 0 or y % 400 == 0))
