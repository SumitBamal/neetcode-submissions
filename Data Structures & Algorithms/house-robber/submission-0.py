class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        ans =nums[0]
        ans1 =max(nums[0],nums[1])
        n = len(nums)
        for i in nums[2:]:
            t = ans1
            ans1 = max(ans1,ans+i)
            ans = t
        return ans1

        