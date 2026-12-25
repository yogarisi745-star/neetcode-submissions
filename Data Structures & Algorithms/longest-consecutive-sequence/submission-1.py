class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        nl=[]
        for i in range(len(nums)-1):
            if nums[i]==nums[i+1]:
                continue
            if nums[i]+1==nums[1+i]:
                nl.append(nums[i])
            else:
                nl.append("")
        res=[]
        c=1
        res = []
        c = 1
        for x in nl:
            if x != "":
                c += 1
            else:
                res.append(c)
                c = 1
        res.append(c)
        return max(res)


