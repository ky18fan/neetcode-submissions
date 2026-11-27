class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(0, n + 1):
            counter = 0
            for j in range(0, len(str(bin(i)))):
                if (i & (1 << j)) != 0:
                    counter += 1
            res.append(counter)
        return res
