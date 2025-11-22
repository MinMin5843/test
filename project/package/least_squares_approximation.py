from typing import List, Tuple

def least_squares_fit(x_values: List[float], y_values: List[float]) -> Tuple[float, float]:
    """
    Calculates least squares linear regression coefficients using the XTX|XTY method for one core
    to a file.

    Args: 
        x_values: List of x data points (the time stamps).
        y_values: List of y data points (the core readings).
    
    Yields:
        A tuple (b, m) containing the intercept and slope of the regression line.
    """
    if len(x_values) != len(y_values):
        raise ValueError("x_values and y_values must have the same length")
    
    n=len(x_values)
    sum_of_x = sum(x_values)
    sum_of_y = sum(y_values)
    sum_of_xx = sum(x * x for x in x_values)
    sum_of_xy = sum(x * y for x, y in zip(x_values, y_values))

    denominator = n * sum_of_xx - sum_of_x ** 2
    if denominator == 0:
        raise ValueError("Denomiator is zero; cannot compute last squares fit")
    m = (n * sum_of_xy - sum_of_x * sum_of_y) / denominator
    b = (sum_of_y - m * sum_of_x) / n
    
    return b, m