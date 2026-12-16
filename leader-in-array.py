class Solution:
    def leaders(self, nums):
        maxi = nums[-1]
        n = len(nums)
        res = [nums[-1]]
        for i in range(n-2,-1,-1):
            if nums[i] > maxi:
                res.append(nums[i])
                maxi = nums[i]
        res.reverse()
        return res
