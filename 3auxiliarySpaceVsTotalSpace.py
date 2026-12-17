# Auxiliary space: Only the new temporary variables, lists, sets, dicts, or ""call frames"" the algorithm creates while executing.

#A call frame (stack frame) is a block of memory created when a function is called.
#  It stores the information needed to execute that function, including its arguments, local variables, and
#  where execution should resume when it returns.

# • Total space: Input space + auxiliary space (when counting the input too).

def sum_list(arr):
    total = 0       # 1 integer -> O(1) auxiliary space
    for x in arr:   # loop variable x -> O(1) auxiliary space
        total += x
    # Auxiliary space: O(1)
    # Total space (including input arr): O(n)
    return total


# • O(1) auxiliary space: Fixed number of scalar variables (i, count, total, left, right) regardless of whether n = 10 or n = 10,000,000.
def calculate_sum(numbers):
    total = 0

    for number in numbers:
        total += number

    return total

# • O(n) auxiliary space: A new array, hash set, dictionary, or queue that stores up to one entry per input item (or proportional to n).
def double_numbers(numbers):
    result = []

    for number in numbers:
        result.append(number * 2)

    return result
# • O(n^2) auxiliary space: A 2D grid/matrix of size n x n or pairwise table created during execution.
def generate_pairs(numbers):
    pairs = []

    for x in numbers:
        for y in numbers:
            pairs.append((x, y))

    return pairs

### Nested loops do not necessarily consume more space
def example(n):
    count = 0

    for i in range(n):
        for j in range(n):
            count += 1

    return count

###modifies the original list instead of creating another list is O(1)