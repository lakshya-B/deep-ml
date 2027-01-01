import math


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    if dx >0 and method == "forward":
        return (f(x+dx) - f(x))/dx
    elif dx >0 and method == "centered":
        return (f(x+dx)-f(x-dx))/(2*dx)
    else:
        raise ValueError("Invalid args")



def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""
    if dx >0 and method == "forward":
        return (f(x+(2*dx)) -(2*(f(x+dx)))+ f(x))/(dx ** 2)
    elif dx >0 and method == "centered":
        return (f(x+dx)-(2*f(x)) +f(x-dx))/(dx ** 2)
    else:
        raise ValueError("Invalid args")


def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""
    if derivative == 1:
        func = first_derivative
    elif derivative == 2:
        func = second_derivative
    else:
        raise ValueError("Invalid args")

    e1 = abs(func(f, x, dx, method) - exact)
    e2 = abs(func(f, x, dx/2, method) - exact)

    if e1 < 1e-9 or e2 < 1e-9:
        return None

    return round(math.log2(e1/e2), 2)


