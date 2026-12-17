class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s={}
        count_t={}
        if len(s) != len(t):
            return False
        for letters in s:
            count_s[letters]=count_s.get(letters,0) +1
        for letters in t:
            count_t[letters]=count_t.get(letters,0) +1
        return count_t==count_s
            