class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        dic = {}
        arr = s.split()
        seen = set()
        if len(pattern) != len(arr):
            return False
        for i in range(len(arr)):
            ch = pattern[i]
            word = arr[i]
            if ch in dic:
                if dic[ch] != word:
                    return False
            else:
                if word in seen:
                    return False
                dic[ch] = word
                seen.add(word)
        return True