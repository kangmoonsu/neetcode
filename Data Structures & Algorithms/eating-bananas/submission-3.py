class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 1, 4
        l, r = 1, max(piles)
        # res = 4
        res = r

        while l <= r: 
            k = (l + r) // 2

            totalTime = 0
            for p in piles:
                totalTime += math.ceil(p / k)
            if totalTime <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res