class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        from heapq import heapify, heappop, heappush
        H = [-w for w in stones]
        heapify(H)
        while len(H) > 1:
            x = -heappop(H)
            y = -heappop(H)
            if x != y:
                heappush(H, -(x - y))
        return -H[0] if H else 0
