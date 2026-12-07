# === Stage 23: Аномальные значения ===
# Project: FlashDeck
from statistics import mean


def find_anomalies(values):
    """Detect anomalous values in a numeric field using a simple statistical method.

    Values that fall outside the interval [mean - 2*std, mean + 2*std] are
    considered anomalies. Works on a list of numeric values.
    """
    if not values:
        return []

    mean_value = mean(values)
    std_value = (sum((x - mean_value) ** 2 for x in values) / len(values)) ** 0.5

    if std_value == 0:
        return []

    lower_bound = mean_value - 2 * std_value
    upper_bound = mean_value + 2 * std_value
    return [value for value in values if value < lower_bound or value > upper_bound]
