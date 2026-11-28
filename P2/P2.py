def max_product_of_three(a):
    a.sort()
    n = len(a)

    # Multiply the three largest values.
    product1 = a[n - 3] * a[n - 2] * a[n - 1]

    # Two negative values makes a positive product.
    product2 = a[0] * a[1] * a[n - 1]

    if product1 > product2:
        return product1

    return product2