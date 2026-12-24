class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        g = {i: chars.count(i) for i in set(chars)}.get
        A = 0
        for w in words:
            for i in set(w):
                if w.count(i) > g(i, 0):
                    break
            else:
                A += len(w)
        return A
