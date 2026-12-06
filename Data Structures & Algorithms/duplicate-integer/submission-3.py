class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        if len(nums) != len(list(set(nums))):
            return True
        return False
        