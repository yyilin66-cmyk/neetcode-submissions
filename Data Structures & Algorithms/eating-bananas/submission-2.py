class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = r

        while l <=r:
            time = 0
            m = (l+r) // 2
            for pile in piles:
                time += math.ceil(pile/m)
            if time <= h:
                r = m-1
                res = min(res,m)
            else:
                l = m+1
        return res


        