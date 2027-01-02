class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        nums = []
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                nums.append(matrix[i][j])
        l,r = 0,len(nums)-1
        while l <=r:
            m = (l+r) //2
            if nums[m]< target:
                l = m+1
            elif nums[m]>target:
                r = m-1
            else:
                return True
        return False

        