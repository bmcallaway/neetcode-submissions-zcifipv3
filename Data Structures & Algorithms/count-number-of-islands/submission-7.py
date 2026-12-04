class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        pars = {}
        size = {}
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    pars[(row, col)] = (row, col)
                    size[(row, col)] = 1

        def find(x):
            if x != pars[x]:
                return find(pars[x])
            else: return x
        def join(u, v):
            uPar, vPar = find(u), find(v)
            if uPar == vPar:
                return
            uSize, vSize = size[uPar], size[vPar]
            if uSize <= vSize:
                pars[uPar] = vPar
                size[vPar] += uSize
            else:
                pars[vPar] = uPar
                size[uPar] += vSize

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    for dr, dc in directions:
                        row = r + dr
                        col = c + dc
                        if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == "1":
                            join((r, c), (row, col))

        res = 0

        for i, par in pars.items():
            if i == par:
                res += 1
        
        return res

                    
            