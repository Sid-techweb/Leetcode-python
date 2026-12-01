class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        dic= {}
        for i in nums:
            dic[i] = dic.get(i,0)+1
        dic = sorted(dic.items(), key=lambda x:x[1],reverse=True)
        highest = dic[0][1] 
        count = 0
        for key, freq in dic:
            if freq == highest:
                count += 1
        return count * highest