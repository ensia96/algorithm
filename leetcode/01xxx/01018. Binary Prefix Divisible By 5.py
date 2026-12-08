class Solution:
    def prefixesDivBy5(self, nums: list[int]) -> list[bool]:
        r = 0
        return [(r := (2 * r + i) % 5) == 0 for i in nums]
