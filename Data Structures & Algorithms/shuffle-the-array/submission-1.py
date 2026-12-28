class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        nl=[]
        for i in range(n):
            nl.append(nums[i])
            nl.append(nums[n+i])
        return nl