class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        ans = []
        for i  in nums:
            d[i] = d.get(i,0)+1
        topk = sorted(d,key=d.get,reverse = True)
        for i in range(k):
            ans.append(topk[i])
        return ans
