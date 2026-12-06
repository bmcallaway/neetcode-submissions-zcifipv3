class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        visited = [[0] * COLS for _ in range(ROWS)]

        possible = False
        def dfs(cell, idx):
            nonlocal possible
            r, c = cell
            if visited[r][c] == 1:
                return
            visited[r][c] = 1
            if idx == len(word):
                possible = True
                return
            for dr, dc in directions:
                row = dr + r
                col = dc + c
                if 0 <= row < ROWS and 0 <= col < COLS and board[row][col] == word[idx]:
                    dfs((row, col), idx + 1)
            visited[r][c] = 0
            return
        
        for row in range(ROWS):
            for col in range(COLS):
                if board[row][col] == word[0]:
                    dfs((row, col), 1)

        return possible


        ["A","B","C","E"],
        ["S","F","C","S"],
        ["A","D","E","E"]