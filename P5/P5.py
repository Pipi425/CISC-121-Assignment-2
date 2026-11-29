def count_triangles(a):
    a.sort()
    count = 0

    for i in range(2, len(a)):
        left = 0
        right = i - 1

        while left < right:
            if a[left] + a[right] > a[i]:
                # Every index from left through right - 1 works with right.
                count += right - left
                right -= 1
            else:
                # The current left side is too short for any remaining partner.
                left += 1

    return count