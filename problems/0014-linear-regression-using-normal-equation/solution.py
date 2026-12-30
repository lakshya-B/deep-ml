import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    x = np.array(X)
    Y = np.array(y)
    return np.round(np.linalg.inv(x.T @ x) @ (x.T @ Y) , 4)