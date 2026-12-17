# consider this for time complexity

# program A
def get_first(numbers):
    return numbers[0]

# program B
def print_numbers(numbers):
    for number in numbers:
        print(number)

#program C
def print_pairs(numbers):
    for x in numbers:
        for y in numbers:
            print(x, y)


# Input size	Program A	Program B	Program C
# 10	          1	              10    100
# 100	          1	          100	    10,000
# 1,000	          1           	1,000	1,000,000
# 10,000.         1       	10,000	    100,000,000
# Complexity	  O(1). 	O(n)	    O(n²)

# hen it is time complexity it is all abt compitational work growth as the size increase!
# coputational work is number of operation to complete a task