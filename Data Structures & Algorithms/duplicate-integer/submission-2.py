class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        out: dict= {}
        for i in nums:
            out[i] = out.get(i, 0)+1
            if out[i] > 1:
                return True
        return False
        