class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        n = len(nums)
        i = 0        
        while i < n-1:
            prev = nums[i]
            i += 1
            cur = nums[i]
            if prev == cur:
                return True
        return False
            

        