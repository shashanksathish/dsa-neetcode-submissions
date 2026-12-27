class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maximum = 0
        current = 0 
        for i in range(0, len(nums)):
            if nums[i] == 1:
                current+=1
            if nums[i] == 0:
                maximum = max(maximum, current)
                current = 0
        return max(maximum, current)