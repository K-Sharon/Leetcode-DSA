class Solution:
    def reverseBits(self, n: int) -> int:
        binary=bin(n)[2:]
        binary=binary.zfill(32)
        return int(binary[::-1],2)
        