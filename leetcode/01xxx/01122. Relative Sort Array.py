class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        import collections
        C = collections.Counter(arr1)
        A = []
        for i in arr2:
            if i in C:
                A.extend([i] * C[i])
                del C[i]
        for i in sorted(C.keys()):
            A.extend([i] * C[i])
        return A
