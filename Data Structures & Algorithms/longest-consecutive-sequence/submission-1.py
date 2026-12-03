class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ma = set(nums)
        ans = 0
        for i in nums:
            if i-1 not in ma:
                j=1
                while i+j in ma:
                    j+=1
                # ma[i] =1
                ans = max(ans,j)

        return ans