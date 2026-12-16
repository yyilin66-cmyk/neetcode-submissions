class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        target = 0
        for i,a in enumerate(nums):
            if a > 0:
                return res
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l,r = i+1, len(nums)-1
            while l < r:
                cur = a + nums[l] + nums[r]
                if cur > target:
                    r -= 1
                elif cur < target:
                    l += 1
                else:
                    res.append([a,nums[l],nums[r]])
                    l+= 1
                    r-=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return res
        