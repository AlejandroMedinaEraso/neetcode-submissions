class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            x = nums[i] 
            for j in range(len(nums)):
                if (x == nums[j]) and (i != j):
                    return True
        return False
            


        