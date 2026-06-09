import heapq
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=defaultdict(int)
        for x in nums:
            freq[x]+=1
        heap=[]
        for val,f in freq.items():
            heapq.heappush(heap,(f,val))
            if len(heap)>k:
                heapq.heappop(heap)
        return [val for f,val in heap]
