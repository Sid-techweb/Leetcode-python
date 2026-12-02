class Solution:
    def findLucky(self, arr: list[int]) -> int:
        dic = {}
        ans=[-1]
        for i in arr:
            dic[i]=dic.get(i,0)+1
        for i in dic:
            if i == dic[i]:
                ans.append(i)
        answ=max(ans)
        return answ
