class Solution:
    def numPrimeArrangements(self, n: int) -> int:
        from bisect import bisect
        from math import factorial
        p = bisect((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
                   47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97), n)
        return factorial(p) * factorial(n - p) % (10**9 + 7)
