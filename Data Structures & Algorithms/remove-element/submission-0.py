class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        for i in range(0, len(nums)):
            if nums[i] == val:
                nums[i] = None
        nums[:] = [x for x in nums if x is not None]
        return len(nums)

        