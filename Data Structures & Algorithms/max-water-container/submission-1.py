class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        nl=[]            
        left, right = 0 ,n-1
        while left<right:
            l=min(heights[left],heights[right])
            b=right-left
            res=l*b
            nl.append(res)
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
        return max(nl)
        

        


