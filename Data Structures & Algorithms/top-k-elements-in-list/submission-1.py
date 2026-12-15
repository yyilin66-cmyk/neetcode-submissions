class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = {}
        freq = [[] for _ in range(len(nums)+1)]
        for num in nums:
            cnt[num] = 1 + cnt.get(num,0)
        for num, count in cnt.items():
            freq[count].append(num)
        ans = []
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans
        return ans