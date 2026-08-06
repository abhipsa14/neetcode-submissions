class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr=set(nums)
        max_l=0
        if len(nums)==0:
            return 0
        for i in arr:
            if i-1 not in arr:
                curr_i = i
                l = 1
                while curr_i + 1 in arr:
                    curr_i += 1
                    l += 1
                max_l = max(max_l, l)
        return max_l
