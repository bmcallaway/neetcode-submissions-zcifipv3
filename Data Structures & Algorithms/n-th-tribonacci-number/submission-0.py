class Solution:
    def tribonacci(self, n: int) -> int:
        nums = {}
        nums[0] = 0
        nums[1] = 1
        nums[2] = 1

        for i in range(n):
            if i+3 not in nums:
                nums[i + 3] = nums[i] + nums[i + 1] + nums[i + 2]

        return nums[n]