def distinct(a):
    if len(a) == 0:
        return 0

    # Sorting the list with ascending order.
    a.sort()
    count = 1

    # Increase the count by 1 whenever a number differs from the previous one.
    for i in range(1, len(a)):
        if a[i] != a[i - 1]:
            count += 1

    return count