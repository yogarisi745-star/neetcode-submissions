class Solution:
    def countBits(self, n: int) -> List[int]:
        nl=[]
        for i in range(n+1):
            x=bin(i)[2:].count("1")
            nl.append(x)
        return nl