class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        from math import isqrt
        n = (isqrt(8 * candies + 1) - 1) // 2
        q, r = divmod(n, num_people)
        A = []
        for i in range(num_people):
            k = q + (i < r)
            A.append(k * (i + 1) + num_people * k * (k - 1) // 2)
        A[r] += candies - n * (n + 1) // 2
        return A
