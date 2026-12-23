from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ctr = Counter(nums)
        nl=[]
        for num, count in ctr.most_common(k):
            nl.append(num)
        return nl

        