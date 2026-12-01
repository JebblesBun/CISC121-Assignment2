
def solution(M, A):
    # Track which numbers are currently in the window
    seen = [False] * (M + 1)

    left = 0
    count = 0
    n = len(A)

    # Move the right pointer through the array
    for right in range(n):

        # Remove duplicates by moving the left pointer
        while seen[A[right]]:
            seen[A[left]] = False
            left += 1

        # Add the current number to the window
        seen[A[right]] = True

        # Count all distinct slices ending at right
        count += right - left + 1

        # Return the maximum allowed count if exceeded
        if count >= 1_000_000_000:
            return 1_000_000_000

    return count
