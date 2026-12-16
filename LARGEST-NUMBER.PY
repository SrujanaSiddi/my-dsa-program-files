class Solution:
    def largestElement(self, nums):
        if not nums:
            return -1
        maxi = nums[0]
        for num in nums:
            if num > maxi:
                maxi = num
        return maxi