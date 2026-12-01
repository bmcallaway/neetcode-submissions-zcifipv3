class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        # 5 2 0 3
        # 0 1 0 1
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        maxFish = 0
        currFish = 0
        def dfs(pos):
            nonlocal maxFish, currFish
            r, c = pos
            currFish += grid[r][c]
            grid[r][c] = -1

            for dr, dc in directions:
                row = r + dr
                col = c + dc
                if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] > 0:
                    dfs((row, col))

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] > 0:
                    currFish = 0
                    dfs((row, col))
                    maxFish = max(maxFish, currFish)
        
        return maxFish