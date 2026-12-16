def sequential_example(arr):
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
