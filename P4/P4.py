def abs_distinct(a):
    left = 0
    right = len(a) - 1
    count = 0

    while left <= right:
        # The largest absolute value that remains is at one of the ends.
        current = max(abs(a[left]), abs(a[right]))
        count += 1

        # Skip every same number of this absolute value from both ends.
        while left <= right and abs(a[left]) == current:
            left += 1

        while left <= right and abs(a[right]) == current:
            right -= 1

    return count

