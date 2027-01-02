class Solution:
    def minCostToMoveChips(self, position: list[int]) -> int:
        i = sum(p % 2 for p in position)
        return min(i, len(position) - i)
