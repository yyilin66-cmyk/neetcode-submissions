class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1,max(piles)
        res = r
        while l <=r:
            time = 0
            k = (l+r)//2
            for pile in piles:
                time += math.ceil(pile/k)
            if time > h:
                l = k+1
            else:
                res = k
                r = k-1
        return res
        