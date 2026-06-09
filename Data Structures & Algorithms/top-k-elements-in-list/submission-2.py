class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1
        ls=sorted(d.keys(),key=lambda x:d[x],reverse=True)[:k]
        return ls
