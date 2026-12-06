class Solution:
    def removeDuplicates(self, s: str) -> str:
        S = []
        for i in s:
            if S and S[-1] == i:
                S.pop()
            else:
                S.append(i)
        return ''.join(S)
