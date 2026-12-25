class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = defaultdict(set)


        for i in range(9):
            for j in range(9):
                digit = board[i][j]
                if digit == ".":
                    continue
                
                box = ((i // 3), (j // 3))
                
                if (digit in cols[j]):
                    return False
                if (digit in rows[i]):
                    return False
                if (digit in boxes[box]):
                    return False
                cols[j].add(digit)
                rows[i].add(digit)

                
                boxes[box].add(digit)
        return True


            