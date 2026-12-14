class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        arr[:] = bytes(arr).replace(b'\0', b'\0\0')[:len(arr)]
