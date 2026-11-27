class Solution:
    def hammingWeight(self, n: int) -> int:
        counter = 0
        for i in range(0, len(str(bin(n)))):
            if (n & (1 << i)) != 0:
                counter += 1
        return counter
