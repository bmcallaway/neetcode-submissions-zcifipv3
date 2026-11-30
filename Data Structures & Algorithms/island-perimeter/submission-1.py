class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = [[0] * COLS for _ in range(ROWS)]
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        perimeter = 0
        def dfs(cell):
            nonlocal perimeter
            r, c = cell
            if visited[r][c] == 1:
                return
            visited[r][c] = 1
            for dr, dc in directions:
                row = r + dr
                col = c + dc
                if row < 0 or row >= ROWS or col < 0 or col >= COLS:
                    perimeter += 1
                elif grid[row][col] == 0:
                    perimeter += 1
                elif grid[row][col] == 1:
                    dfs((row, col))

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    dfs((row, col))
                    break

        return perimeter


