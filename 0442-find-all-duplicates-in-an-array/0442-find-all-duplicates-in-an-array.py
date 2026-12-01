class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        dic = {}
        arr=[]
        for i in nums:
            dic[i]= dic.get(i,0)+1
        for i in dic:
            if dic[i] >1:
                arr.append(i)
        return arr

