class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0,len(nums)-1
        res = nums[0]
        while l <= r:
            m = (l+r) //2
            if nums[m] <= nums[-1]:
                r = m-1
                res = min(res,nums[m])
            else:
                l = m+1
        return res
        