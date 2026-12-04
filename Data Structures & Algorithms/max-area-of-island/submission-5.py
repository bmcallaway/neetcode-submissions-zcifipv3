class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #  1 1 1 3 4 
        ROWS, COLS = len(grid), len(grid[0])
        pars = {}
        size = {}
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    pars[(row, col)] = (row, col)
                    size[(row, col)] = 1

        def find(x):
            if x != pars[x]:
                return find(pars[x])
            else: return x

        def join(u, v):
            if find(u) == find(v):
                return
            uSize = size[find(u)]
            vSize = size[find(v)]
            if uSize <= vSize:
                pars[find(u)] = find(v)
                size[find(v)] += uSize
            else:
                pars[find(v)] = find(u)
                size[find(u)] += vSize

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    for dr, dc in directions:
                        row = dr + r
                        col = dc + c
                        if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == 1:
                            join((r, c), (row, col))

        return max(size.values()) if size.values() else 0
        
