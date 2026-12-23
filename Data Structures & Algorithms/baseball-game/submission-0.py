class Solution:
    def calPoints(self, operations: List[str]) -> int:
        nl = []
        for i in operations:

            if i=="+":
                s=0
                s+=nl[-1]+nl[-2]
                nl.append(s)
            elif i=="C":
                nl.pop()
            elif i=="D":
                p=1
                p=nl[-1]*2
                nl.append(p)
            else:
                nl.append(int(i))
        return sum(nl)


