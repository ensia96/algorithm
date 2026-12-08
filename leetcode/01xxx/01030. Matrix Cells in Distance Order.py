class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        B = [[] for _ in range(rows + cols - 1)]
        for r in range(rows):
            d = abs(r - rCenter)
            for c in range(cols):
                B[d + abs(c - cCenter)].append([r, c])
        return [c for b in B for c in b]
