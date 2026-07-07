def print_matrix(matrix):
    for row in matrix:
        print(row)
    print()

def transpose_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    result = [[0 for _ in range(rows)] for _ in range(cols)]
    
    for i in range(rows):
        for j in range(cols):
            result[j][i] = matrix[i][j]
            
    return result

def add_matrices(matrixA, matrixB):
    if len(matrixA) != len(matrixB) or len(matrixA[0]) != len(matrixB[0]):
        return "Error: Matrices must have the same dimensions to be added!"
        
    rows = len(matrixA)
    cols = len(matrixA[0])
    
    result = [[0 for _ in range(cols)] for _ in range(rows)]
    
    for i in range(rows):
        for j in range(cols):
            result[i][j] = matrixA[i][j] + matrixB[i][j]
            
    return result

if __name__ == "__main__":
    matrix_1 = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    
    matrix_2 = [
        [7, 8, 9],
        [1, 1, 1]
    ]
    print_matrix(matrix_1)

    print("--- 1. Transpose of Matrix 1 ---")
    transposed = transpose_matrix(matrix_1)
    print_matrix(transposed)

    print("--- 2. Addition (Matrix 1 + Matrix 2) ---")
    added = add_matrices(matrix_1, matrix_2)
    print_matrix(added)
