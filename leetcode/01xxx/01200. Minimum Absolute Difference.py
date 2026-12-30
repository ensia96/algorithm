class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        from operator import sub
        arr.sort()
        b = arr[1:]
        m = min(map(sub, b, arr))
        return [[x, y] for x, y in zip(arr, b) if y - x == m]
