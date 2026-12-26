class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        res=[]
        
        for i in range(n):
            j=i+1
            k=n-1
            while(j<k):
                sum=nums[i]+nums[j]+nums[k]
                if sum==0:
                    res.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                elif sum>0:
                    k=k-1
                elif sum<0:
                    j=j+1
        nl=[]
        seen =set()
        for i in res:
            key = tuple(i)
            if key not in seen:
                seen.add(key)
                nl.append(i)
        return nl
