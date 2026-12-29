def fahr_to_celsius(temp_fahrenheit):
    """Converts fahrenheit to celsius"""
    return (temp_fahrenheit - 32) / 1.8

def temp_classifier(temp_celsius):
    """Classifies temperatures into four categories: Cold, slippery, comfortable, and warm.
    Cold = 0
    Slippery = 1
    Comfortable = 2
    Warm = 3
    """
    if temp_celsius < -2:
        return 0
    elif temp_celsius >= -2 and temp_celsius < 2:
        return 1
    elif temp_celsius >= 2 and temp_celsius < 15:
        return 2
    else:
        return 3