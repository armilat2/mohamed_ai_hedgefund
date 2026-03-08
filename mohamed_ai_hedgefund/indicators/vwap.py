from typing import List, Dict


def calculate_vwap_from_candles(candles: List[Dict[str, float]]) -> float:
    if not candles:
        raise ValueError("candles cannot be empty")

    total_pv = 0.0
    total_volume = 0.0

    for candle in candles:
        high = candle["high"]
        low = candle["low"]
        close = candle["close"]
        volume = candle["volume"]

        typical_price = (high + low + close) / 3
        total_pv += typical_price * volume
        total_volume += volume

    if total_volume == 0:
        raise ValueError("total volume cannot be zero")

    return total_pv / total_volume