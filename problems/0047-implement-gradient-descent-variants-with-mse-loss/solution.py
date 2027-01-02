import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    m = len(X)
    weights = np.array(weights, dtype=float).copy()

    # Determine number of samples per update
    if method == 'batch':
        batch_size = m

    elif method == 'stochastic':
        batch_size = 1

    elif method == 'mini_batch':
        pass  # Use the provided batch_size

    else:
        raise ValueError("Invalid method")

    for epoch in range(n_epochs):

        for i in range(0, m, batch_size):

            # Get current batch
            X_batch = X[i:i + batch_size]
            y_batch = y[i:i + batch_size]

            # Actual number of samples in this batch
            k = len(X_batch)

            # Predictions
            y_pred = X_batch @ weights

            # Error
            error = y_pred - y_batch

            # Gradient of MSE
            gradient = (2 / k) * (X_batch.T @ error)

            # Update weights
            weights -= learning_rate * gradient

    return weights
    
