def build_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(i * j)
        matrix.append(row)

    # Time: O(n^2) loops
    # Auxiliary space: O(n^2) because matrix stores n * n integers
    return matrix
print(build_matrix(5))