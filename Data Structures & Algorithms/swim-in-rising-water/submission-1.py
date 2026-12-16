class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        heap = [(grid[0][0], (0, 0))]
        minTimes = {}
        directions = ((0, 1), (1, 0), (-1, 0), (0, -1))
        ROWS, COLS = len(grid), len(grid[0])
        while heap:
            minTime, cell = heapq.heappop(heap)
            if cell == (ROWS - 1, COLS - 1):
                return minTime
            if minTime >= minTimes.get(cell, float("inf")):
                continue
            minTimes[cell] = minTime
            for dr, dc in directions:
                row = cell[0] + dr
                col = cell[1] + dc
                if 0 <= row < ROWS and 0 <= col < COLS:
                    heapq.heappush(heap, (max(minTime, grid[row][col]), (row, col)))

        return -1

