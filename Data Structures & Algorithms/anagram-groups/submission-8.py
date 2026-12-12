class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic_freq={}
        for word in strs:
            dic_ch_freq={}
            for ch in word:
                if ch not in dic_ch_freq:
                    dic_ch_freq[ch]=1
                else:
                    dic_ch_freq[ch]+=1
            t=tuple(sorted(dic_ch_freq.items()))
            if t not in dic_freq:
                dic_freq[t]=[word]
            else:
                dic_freq[t].append(word)
        return list(dic_freq.values())
