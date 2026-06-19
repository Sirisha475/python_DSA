def print_numbers(n):
    # Base Case: Stop when n is 0
    if n == 0:
        return
    
    # Recursive step
    print_numbers(n - 1)
    
    # Print after the recursive call returns
    print(n)

print_numbers(5)
