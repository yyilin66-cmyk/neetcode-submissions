from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        bucket = [[] for _ in range(n+1)]
        cnt = Counter(nums)
        for key, value in cnt.items():
            bucket[value].append(key)
        ans = []
        for i in range(n,0,-1):
            for num in bucket[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans
        return ans
