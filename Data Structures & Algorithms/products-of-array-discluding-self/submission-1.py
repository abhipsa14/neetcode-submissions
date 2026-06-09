class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [0] * n
        prefix = [0] * n
        suffix = [0] * n

        # prefix[i] = product nums[0]..nums[i]

        prefix[0]=suffix[n-1]=1
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        # suffix[i] = product nums[i]..nums[n-1]
        
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        for i in range(n):
            output[i] = (prefix[i] * suffix[i])

        return output