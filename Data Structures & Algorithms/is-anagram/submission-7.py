class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        fre_s={}
        fre_t={}
        for i in s:
            if i in fre_s:
                fre_s[i]+=1
            else:
                fre_s[i]=1
        for i in t:
            if i in fre_t:
                fre_t[i]+=1
            else:
                fre_t[i]=1
        for i in fre_s.keys():
            if i not in fre_t.keys():
                return False
            if fre_s[i]!=fre_t[i]:
                return False
        return True
