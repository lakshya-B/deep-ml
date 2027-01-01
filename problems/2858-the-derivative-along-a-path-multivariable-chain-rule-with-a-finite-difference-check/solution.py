import math


def path_derivative(grad_f, x, dx, y, dy, t):
    """[f_x * x'(t), f_y * y'(t), their sum] at the point (x(t), y(t)), each rounded to 4 decimals."""
    # Current position
    x_val = x(t)
    y_val = y(t)

    # Partial derivatives at the current position
    fx, fy = grad_f(x_val, y_val)

    term_x = fx * dx(t)
    term_y = fy * dy(t)
    total = term_x + term_y

    return [
        round(float(term_x), 4),
        round(float(term_y), 4),
        round(float(total), 4)
    ]


def numeric_path_derivative(f, x, y, t, h=1e-5):
    """Centered finite difference of g(t) = f(x(t), y(t)), rounded to 4 decimals."""
    if h <= 0:
        raise ValueError("h must be positive")

    g_plus = f(x(t+h), y(t+h))
    g_minus = f(x(t-h), y(t-h))

    result = (g_plus - g_minus) / (2*h)

    return round(float(result), 4)


def chain_rule_check(f, grad_f, x, dx, y, dy, ts, h=1e-5, tol=1e-3):
    """(max_gap, passed): the largest |chain rule - finite difference| over ts, and whether it is <= tol."""
    if not ts:
        raise ValueError("ts cannot be empty")

    gaps = []

    for t in ts:
        analytical = path_derivative(grad_f, x, dx, y, dy, t)[2]

        numerical = numeric_path_derivative(f, x, y, t, h)

        gap = abs(analytical - numerical)
        gaps.append(gap)

    max_gap = round(max(gaps), 4)

    return (max_gap, max_gap <= tol)
