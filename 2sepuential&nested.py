def sequential_example(arr):  # when we talk abt arry python has 1, dynamic arrys(pythonList) 2, static arry (Tuple)
    n = len(arr)
    total = 0

    # Loop 1: runs n times -> O(n)
    for i in range(n):
        total += arr[i]

    # Loop 2: runs n times -> O(n)
    for j in range(n):
        print(arr[j])

    # Total time: O(n) + O(n) = O(2n) -> O(n)
    # Auxiliary space: only `n`, `total`, `i`, `j` -> O(1)
    return total






def independent_nested(arr):
    n = len(arr)
    pairs = 0

    # Outer loop runs n times
    for i in range(n):
        # Inner loop runs n times for EACH i
        for j in range(n):
            pairs += 1

    # Total time: n * n = O(n^2)
    # Auxiliary space: O(1)
    return pairs







def two_inputs_nested(a, b):
    matches = 0
    for x in a:          # n steps
        for y in b:      # m steps per x
            if x == y:
                matches += 1
    # Time: O(n * m) | Space: O(1)
    return matches




# # Space Complexity in Loops
# Space complexity measures extra memory used relative to input size n 



# • A single variable (total, count, i, j): O(1) space—memory does not grow when n increases from 10 to 1,000,000.
# • Appending one item per loop iteration to a new list/set/map: O(n) space.
# • Building a 2D grid of n rows by n columns inside nested loops: O(n^2) space.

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
