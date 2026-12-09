class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        cache = [-1] * len(nums)

        def dfs(i, numbers):
            if i >= len(numbers):
                return 0
            if cache[i] != -1:
                return cache[i]
            if i == len(numbers) - 1:
                cache[i] = numbers[i]
            else:
                cache[i] = max(numbers[i] + dfs(i + 2, numbers), dfs(i + 1, numbers))
            return cache[i]

        start = dfs(0, nums[:-1])
        cache = [-1] * len(nums)
        end =  dfs(0, nums[1:])
        return max(start, end)
        