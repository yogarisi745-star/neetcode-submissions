class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        window_sum=0
        max_sum=nums[0]
        for i in nums:
            window_sum+=i
            max_sum=max(max_sum,window_sum)
            if window_sum<0:
                window_sum=0
        return max_sum