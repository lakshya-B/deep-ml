import numpy as np

def online_simple_regression(xs, ys):
    # return (N, 2) array of (w0, w1) after each point
    n = 0

    mean_x = 0.0
    mean_y = 0.0

    Mxx = 0.0
    Mxy = 0.0

    result = []

    for x, y in zip(xs, ys):
        n += 1

        # Difference from old means
        dx = x - mean_x
        dy = y - mean_y

        # Update means
        mean_x += dx / n
        mean_y += dy / n

        # Update variance and covariance
        Mxx += dx * (x - mean_x)
        Mxy += dx * (y - mean_y)

        # Calculate regression coefficients
        if Mxx == 0:
            w1 = 0.0
            w0 = mean_y
        else:
            w1 = Mxy / Mxx
            w0 = mean_y - w1 * mean_x

        result.append([w0, w1])

    return np.array(result).reshape(-1, 2)
