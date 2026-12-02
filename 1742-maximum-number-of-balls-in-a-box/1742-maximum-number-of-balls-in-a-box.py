class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        dic = {}
        for i in range(lowLimit, highLimit+1):
            if i < 10:
                dic[i]= dic.get(i,0)+1
            else:
                sum=0
                ele =i
                siz= len(str(i))
                for i in range(siz):
                    dig = ele%10
                    ele = ele //10
                    sum+=dig
                dic[sum]= dic.get(sum,0)+1
        dic = sorted(dic.items(), key = lambda x:x[1], reverse=True)
        ans=dic[0][1]
        return ans