from typing import List


def calculate_ema_series(values: List[float], period: int) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    if period <= 0:
        raise ValueError("period must be positive")

    if len(values) < period:
        return sum(values) / len(values)

    multiplier = 2 / (period + 1)
    ema = sum(values[:period]) / period

    for price in values[period:]:
        ema = (price - ema) * multiplier + ema

    return ema