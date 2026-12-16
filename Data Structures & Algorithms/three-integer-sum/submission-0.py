class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = -nums[i]
            pairs = self.twoSum(nums[i+1:], target)
            for p in pairs:
                ans.append([nums[i], p[0], p[1]])
        return ans

    def twoSum(self, nums, target):
        res = []
        l, r = 0, len(nums) - 1
        while l < r:
            cur = nums[l] + nums[r]
            if cur < target:
                l += 1
            elif cur > target:
                r -= 1
            else:
                res.append((nums[l], nums[r]))
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and nums[r] == nums[r + 1]:
                    r -= 1
        return res