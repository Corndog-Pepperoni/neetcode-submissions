class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Create sets to keep track of what was seen in a row, column, and box
        r = defaultdict(set)
        c = defaultdict(set)
        b = defaultdict(set)

        # For each row
        for row_index in range(len(board)):
            # For each number in the row
            for num_index in range(len(board[row_index])):
                val = board[row_index][num_index]
                # Skip periods; only consider nums
                if val == ".":
                    continue

                # If the value was seen in the current row, column, or box
                if (val in c[num_index] or
                    val in r[row_index] or
                    val in b[(row_index // 3, num_index // 3)]):
                    return False

                # Add the current val to its respective row, column, and box
                c[num_index].add(val)
                r[row_index].add(val)
                # // 3 not % 3 because using % 3 would keep the values of the old box for consideration in
                # the if statement
                # We want to start a fresh new box instead
                b[(row_index // 3, num_index // 3)].add(val)
        
        return True