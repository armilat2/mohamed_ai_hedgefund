from typing import List, Dict


def calculate_true_ranges(candles: List[Dict[str, float]]) -> List[float]:
    if len(candles) < 2:
        return []

    true_ranges = []

    for i in range(1, len(candles)):
        current_high = candles[i]["high"]
        current_low = candles[i]["low"]
        prev_close = candles[i - 1]["close"]

        tr = max(
            current_high - current_low,
            abs(current_high - prev_close),
            abs(current_low - prev_close)
        )
        true_ranges.append(tr)

    return true_ranges


def calculate_atr_from_candles(candles: List[Dict[str, float]], period: int = 14) -> float:
    true_ranges = calculate_true_ranges(candles)

    if not true_ranges:
        raise ValueError("not enough candles to calculate ATR")

    if len(true_ranges) < period:
        return sum(true_ranges) / len(true_ranges)

    recent_tr = true_ranges[-period:]
    return sum(recent_tr) / period