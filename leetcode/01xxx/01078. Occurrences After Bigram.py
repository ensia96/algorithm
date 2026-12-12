class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        W = text.split()
        return [k for i, j, k in zip(W, W[1:], W[2:]) if i == first and j == second]
