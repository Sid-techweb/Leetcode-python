class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        arr=list(s)
        dic = {}
        for i in arr:
            dic[i]=dic.get(i,0)+1
        rn = dic[arr[0]]
        for i in dic:
            if dic[i]!=rn:
                return False
        return True