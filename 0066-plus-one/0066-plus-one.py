class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        if min(digits)==9 and max(digits)==9:
            digits.append(0)
            for i in range(1,len(digits)):
                digits[i]=0
            digits[0]=1
        else:
            right = len(digits)-1
            while right >=0:
                if digits[right]==9:
                    digits[right]=0
                    right-=1
                else:
                    digits[right]+=1
                    break
        return digits
