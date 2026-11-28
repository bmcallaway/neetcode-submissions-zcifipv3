class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific, atlantic = set(), set()

        ROWS, COLS = len(heights), len(heights[0])

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


        def pacificBfs(pos):
            visited = [[0] * COLS for _ in range(ROWS)]
            q = deque()
            q.append(pos)

            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    pacific.add((r, c))
                    for dr, dc in directions:
                        row = r + dr
                        col = c + dc
                        if 0 <= row < ROWS and 0 <= col < COLS and heights[row][col] >= heights[r][c] and visited[row][col] != 1:
                            visited[row][col] = 1
                            q.append((row, col))

        def atlanticBfs(pos):
            visited = [[0] * COLS for _ in range(ROWS)]
            q = deque()
            q.append(pos)

            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    atlantic.add((r, c))
                    for dr, dc in directions:
                        row = r + dr
                        col = c + dc
                        if 0 <= row < ROWS and 0 <= col < COLS and heights[row][col] >= heights[r][c] and visited[row][col] != 1:
                            visited[row][col] = 1
                            q.append((row, col))
            
        for col in range(COLS):
            pacificBfs((0, col))
        for row in range(ROWS):
            pacificBfs((row, 0))

        for col in range(COLS):
            atlanticBfs((ROWS - 1, col))
        for row in range(ROWS):
            atlanticBfs((row, COLS - 1))
        result = []
        for pos in pacific:
            if pos in atlantic:
                result.append([pos[0], pos[1]])

        return result

