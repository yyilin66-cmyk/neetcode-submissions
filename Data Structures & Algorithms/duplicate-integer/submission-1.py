from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cnt = Counter(nums)
        for value in cnt.values():
            if value > 1:
                return True
        return False

        