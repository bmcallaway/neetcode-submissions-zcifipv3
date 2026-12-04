class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(cell):
            r, c = cell
            grid[r][c] = "v"
            for dr, dc in directions:
                row = r + dr
                col = c + dc
                if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == "1":
                    dfs((row, col))
        res = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    res += 1
                    dfs((row, col))

        return res

                    
            