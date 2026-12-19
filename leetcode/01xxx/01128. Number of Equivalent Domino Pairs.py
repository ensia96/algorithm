class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        C = [0] * 100
        A = 0
        for a, b in dominoes:
            k = a * 10 + b if a < b else b * 10 + a
            A += C[k]
            C[k] += 1
        return A
