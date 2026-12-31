import math
import numpy as np

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    detrended_data = []
    for i in range(len(consumption_data)):
        trend = 10 * (math.sin((2 * PI * (i+1))/10))
        detrended_data.append(consumption_data[i] - trend)
    # 2) Perform linear regression on the detrended data.
    # x = [1,2...10], Y = detrended_data
    days = [[1,i] for i in range(1,11)]
    x = np.array(days)
    Y = np.array(detrended_data)
    w =  np.linalg.inv(x.T@x)@(x.T@Y)
    # 3) Predict day 15's base consumption.
    base_15 = [1,15] @ w
    # 4) Add the day 15 fluctuation back.
    day_15 = base_15 + 10 * (math.sin((2 * PI * (15))/10))
    # 5) Round, then add a 5% safety margin (rounded up).
    round_15 = np.rint(day_15)
    final = round_15 * (1.05)
    # 6) Return the final integer.
    return math.ceil(final)