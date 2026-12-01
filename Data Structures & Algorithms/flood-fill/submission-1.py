class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        ROWS, COLS = len(image), len(image[0])

        visited = [[0] * COLS for _ in range(ROWS)]

        q = deque()
        q.append((sr, sc))

        ogColor = image[sr][sc]

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                image[r][c] = color
                visited[r][c] = 1
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if 0 <= row < ROWS and 0 <= col < COLS and image[row][col] == ogColor and visited[row][col] == 0:
                        q.append((row, col))
                
        return image