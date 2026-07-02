

def predict_trend(value: float):

    if value > 50:
        return "UP", float(value)
    return "DOWN", float(value)
