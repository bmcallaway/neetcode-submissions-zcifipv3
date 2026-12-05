class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1, 0), (0, 1)]
        edges = []
        pars = {}
        size = {}
        for r in range(ROWS):
            for c in range(COLS):
                pars[(r, c)] = (r, c)
                size[(r, c)] = 1
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if 0 <= row < ROWS and 0 <= col < COLS:
                        effort = abs(heights[r][c] - heights[row][col])
                        edges.append([(r, c), (row, col), effort])    

        def find(x):
            if x != pars[x]:
                return find(pars[x])
            else: return x

        def join(u, v):
            uPar, vPar = find(u), find(v)
            if uPar == vPar:
                return False
            uSize, vSize = size[uPar], size[vPar]
            if uSize > vSize:
                uPar, vPar = vPar, uPar
            pars[uPar] = vPar
            size[vPar] += uSize
            return True
        for cell, nei, effort in sorted(edges, key=lambda edge: edge[2]):
            join(cell, nei)
            if find((0, 0)) == find((ROWS - 1, COLS - 1)):
                return effort

        return 0

        