def triangle(a):
    # Sort the list so every third value in each group formed is the largest.
    a.sort()

    for i in range(len(a) - 2):
        # Check whether the two smaller sides add up to a value that's more than the third.
        if a[i] + a[i + 1] > a[i + 2]:
            return 1

    return 0