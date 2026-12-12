class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        ans = float('-inf')

        for i in range(n):
            original = nums[i]

            nums[i] = 10**5
            ans = max(ans, max(
                nums[n-1] * nums[n-2] * nums[n-3],
                nums[0] * nums[1] * nums[n-1]
            ))

            nums[i] = -10**5
            ans = max(ans, max(
                nums[n-1] * nums[n-2] * nums[n-3],
                nums[0] * nums[1] * nums[n-1]
            ))

            nums[i] = original

        return ans