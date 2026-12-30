def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    total = 0
    for i in range(len(actual)):
        total += (forecast[i] - actual[i])**2
    return total / len(actual)
    
