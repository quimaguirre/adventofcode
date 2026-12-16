mode = 'rotation' # 'normal' (part one) or 'rotation' (part two)

# Read the input as a matrix
matrix = []
with open('input.txt') as input_fd:
    for line in input_fd:
        matrix.append(line.strip())

max_col = len(matrix[0])
max_row = len(matrix)

square_count = 0
for r1 in range(max_row):
    for c1 in range(max_col):
        # Define the first vertex of the square
        item1 = matrix[r1][c1]
        if item1 == '#':
            if mode == 'normal':
                # Iterate over the next columns until finding another #
                next_cols = range(c1+1, max_col)
                for c2 in next_cols:
                    item2 = matrix[r1][c2]
                    if item2 == '#':
                        r2 = r1+c2-c1
                        # Make sure not to surpass max row
                        if r2 < max_row:
                            # Check if the other vertices of the square are #
                            item3 = matrix[r2][c1]
                            item4 = matrix[r2][c2]
                            if item3 == '#' and item4 == '#':
                                square_count += 1
                                print(f"Square found! Pos1: {r1}, {c1} ({item1}). Pos2: {r1}, {c2} ({item2}). Pos3: {r2}, {c1} ({item3}). Pos4: {r2}, {c2} ({item4}).")
            elif mode == 'rotation':
                # Iterate over both rows and columns to find rotated squares
                next_cols = range(c1+1, max_col)
                # Allow same row as initial vertex to keep finding non-rotated squares
                next_rows = range(r1, max_row)
                for c2 in next_cols:
                    for r2 in next_rows:
                        item2 = matrix[r2][c2]
                        if item2 == '#':
                            col_dist = c2 - c1
                            row_dist = r2 - r1
                            # Make sure not to surpass max row or negative col
                            if r2+col_dist < max_row and c1-row_dist >= 0:
                                item3 = matrix[r2+col_dist][c2-row_dist]
                                item4 = matrix[r1+col_dist][c1-row_dist]
                                if item3 == '#' and item4 == '#':
                                    square_count += 1
                                    print(f"Square found! Pos1: {r1}, {c1} ({item1}). Pos2: {r2}, {c2} ({item2}). Pos3: {r2+col_dist}, {c2-row_dist} ({item3}). Pos4: {r1+col_dist}, {c1-row_dist} ({item4}).")
            else:
                raise ValueError(f"Incorrect mode {mode}! Valid modes: normal or rotation.")

print(square_count)
