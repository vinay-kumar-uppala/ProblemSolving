"""
Problem: Finding the maximum sum of a subarray

Input:
An array of integers.
Find the contiguous subarray (containing at least one element) which has the maximum possible sum,
and return that sum.

Examples:
arr = [5, 4, 1, 7, 8] → Output: 25
arr = [-2, -4] → Output: -2
arr = [2, 3, -8, 7, -1, 2, 3] → Output: 11
"""

# -----------------------------
# Brute Force Approach
# -----------------------------
# Check every possible subarray, calculate its sum,
# and track the maximum sum found.

arr = [5, 4, 1, 7, 8]  # Example array
maxSum = arr[0]

for i in range(len(arr)):
    subArrSum = arr[i]
    if subArrSum > maxSum:
        maxSum = subArrSum
    for j in range(i + 1, len(arr)):
        subArrSum += arr[j]
        if subArrSum > maxSum:
            maxSum = subArrSum

print(f"Brute Force: Maximum subarray sum = {maxSum}")


# -----------------------------
# Optimized Approach (Kadane’s Algorithm)
# -----------------------------
"""
Idea:
Maintain a running sum as we iterate through the array.
At each step, decide whether to:
- Continue the current subarray by adding the current element, OR
- Start a new subarray from the current element.

Keep track of the maximum sum seen so far.
This ensures O(n) time complexity.
"""

arr = [-2, 1, 2, -1, 2]  # Example array

global_max_sum = current_max_sum = arr[0]
startIndex = endIndex  = 0

for i in range(1, len(arr)):
    local_sum = current_max_sum + arr[i]

    # Decide whether to start fresh or continue
    if arr[i] > local_sum:
        current_max_sum = arr[i]
        startIndex = i
    else:
        current_max_sum = local_sum

    # Update global max if needed
    if current_max_sum > global_max_sum:
        global_max_sum = current_max_sum
        endIndex = i

print(f"Optimized (Kadane’s): Maximum subarray sum = {global_max_sum}")
print(f"Subarray indices = ({startIndex}, {endIndex})")
