def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    if len(a) != len(b):
        return None
    total = 0
    for dim in range(len(a)):
        total += (b[dim] - a[dim])**2
    return (total)**(0.5)
