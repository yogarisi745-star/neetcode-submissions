class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nl = set()
        for i in nums:
            if i in nl:
                return True
            nl.add(i)
        return False