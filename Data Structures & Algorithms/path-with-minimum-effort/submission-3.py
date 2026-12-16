class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

        adjMap = collections.defaultdict(list)
        efforts = {}

        ROWS, COLS = len(heights), len(heights[0])

        for r in range(ROWS):
            for c in range(COLS):
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if 0 <= row < ROWS and 0 <= col < COLS:
                        adjMap[(r, c)].append(((row, col), abs(heights[row][col] - heights[r][c])))

        heap = [(0, (0, 0))]
        
        while heap:
            pathEffort, cell = heapq.heappop(heap)
            if cell == (ROWS - 1, COLS - 1): return pathEffort
            if pathEffort >= efforts.get(cell, float("inf")):
                continue
            efforts[cell] = pathEffort
            for nei, effort in adjMap[cell]:
                heapq.heappush(heap, (max(pathEffort, effort), nei))

        return efforts[(ROWS - 1, COLS - 1)]

