class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        from collections import Counter
        c=Counter(arr)
        seen=0
        for value,count in c.items():
            if count==1:
                seen+=1
                if seen==k:
                    return value
        return ""