def solution(A):
    # Sort the array
    A.sort()

    left = 0
    right = len(A) - 1

    result = float('inf')

    # Problem lets the same index used twice
    while left <= right:
        current_sum = A[left] + A[right]

        # The three cases are that the sum is positive, the sum is negative, and the sum is zero

        result = min(result, abs(current_sum))

        if current_sum == 0:
            return 0

        elif current_sum < 0:
            left += 1

        else:
            right -= 1

    return result