class Solution:
    def isAnagram(self, s: str, t: str) -> str:
        return sorted(s)==sorted(t)