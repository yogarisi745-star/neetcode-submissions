class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        left, right = 0, 1
        best =0
        while right<n:
            if prices[left]<prices[right]:
                curr=prices[right]-prices[left]
                best=max(best,curr)
            else:
                left=right
            right+=1
        return best
        