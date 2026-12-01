
def solution(A):
    # Sort the array
    A.sort()

    count = 0
    n = len(A)

    # Choose the first side
    for P in range(n - 2):

        # Start the third pointer after Q
        R = P + 2

        # Choose the second side
        for Q in range(P + 1, n - 1):

            # Move R while the three sides form a triangle
            while R < n and A[P] + A[Q] > A[R]:
                R += 1

            # Count all valid triangles ending before R
            count += R - Q - 1

    # Return the total number of triangles
    return count
