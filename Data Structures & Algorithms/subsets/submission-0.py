class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def backtrack(nums, res):
            ans.append(res.copy())
            if not nums:
                return
            
            for i in range(len(nums)):
                res.append(nums[i])
                backtrack(nums[i+1:], res)
                res.pop()
        
        backtrack(nums, [])
        return ans
         