def deep_copy(L):
    """Deep copies a list of arbitrary nesting depth, limited by Python's recursive depth limit."""

    if type(L) != list:
        return L

    copied = []

    for elem in L:
        copied.append(deep_copy(elem))

    return copied
