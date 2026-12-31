class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        import collections
        C = collections.Counter(arr)
        return len(C) == len(set(C.values()))
