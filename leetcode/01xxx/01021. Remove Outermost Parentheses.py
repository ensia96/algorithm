class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        d, A = 0, []
        for c in s:
            if c == '(':
                if d:
                    A.append(c)
                d += 1
            else:
                d -= 1
                if d:
                    A.append(c)
        return ''.join(A)
