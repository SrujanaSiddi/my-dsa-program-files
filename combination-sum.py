class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        n = len(candidates)
        final = []
        def helper(i, rem, arr):
            if rem == 0:
                final.append(arr[:])
                return
            if i == n or rem < 0:
                return
            arr.append(candidates[i])
            helper(i, rem - candidates[i], arr)
            arr.pop()
            helper(i+1, rem, arr)
        helper(0, target, [])
        return final
            
        