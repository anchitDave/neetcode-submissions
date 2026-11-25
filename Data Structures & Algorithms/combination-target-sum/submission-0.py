from typing import List

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        
        def findTarget(start, curr, target):
            if target == 0:
                res.append(curr.copy())
                return 
            if target < 0:
                return 
            
            for i in range(start, len(nums)):
                curr.append(nums[i])
                findTarget(i, curr, target - nums[i])
                curr.pop()

        findTarget(0, [], target)
        return res