class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        from itertools import islice, pairwise
        from operator import sub
        arr.sort()
        m = min(map(sub, islice(arr, 1, None), arr))
        return [[x, y] for x, y in pairwise(arr) if y - x == m]
