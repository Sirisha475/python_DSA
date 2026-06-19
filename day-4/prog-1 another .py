def find_min_max(arr):
    # Handle edge case for empty array
    if not arr:
        return None, None
        
    # Initialize min and max with the first element
    min_val = arr[0]
    max_val = arr[0]
    
    # Iterate through the array starting from the second element
    for num in arr[1:]:
        if num < min_val:
            min_val = num   # Update minimum
        elif num > max_val:
            max_val = num   # Update maximum
            
    return min_val, max_val

# Example Usage:
numbers = [34, 12, 89, 5, 56, 92, 21]
minimum, maximum = find_min_max(numbers)

print(f"Minimum Element: {minimum}")
print(f"Maximum Element: {maximum}")