class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       ans = {}
       for i in strs:
        freq = [0]*26
        for ch in i:
            freq[ord(ch) - ord('a')] += 1
        key = tuple(freq)
        if key in ans: 
            ans[key].append(i)
        else:
            ans[key] = [i]
       return list(ans.values())