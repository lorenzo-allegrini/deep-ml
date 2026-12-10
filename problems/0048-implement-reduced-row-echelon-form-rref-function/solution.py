import numpy as np

def rref(matrix):
    matrix = np.array(matrix, dtype=float)
    rows, cols = matrix.shape
    pivot_row = 0

    for col in range(cols):
        if pivot_row == rows:
            break

        # Find a nonzero entry in this column among the unused rows.
        for row in range(pivot_row, rows):
            if matrix[row][col] != 0:
                break
        else:
            continue

        # Swap the row we found into the next pivot position.
        matrix[[pivot_row, row]] = matrix[[row, pivot_row]]

        # Make the pivot 1.
        matrix[pivot_row] /= matrix[pivot_row][col]

        # Clear this column in every other row.
        for r in range(rows):
            if r == pivot_row:
                continue
            multiple = matrix[r][col]
            matrix[r] -= multiple * matrix[pivot_row]

        pivot_row += 1

    return matrix



        

    
    
    
