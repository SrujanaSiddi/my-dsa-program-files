class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        lastele = nums[0]
        i = 1
        while i<n:
            if nums[i] == lastele:
                nums.pop(i)
                n -= 1
            else:
                lastele = nums[i]
                i += 1
        return len(nums)