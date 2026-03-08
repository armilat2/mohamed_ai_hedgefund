from typing import Any, Dict, List


def normalize_timeframe(timeframe: str) -> str:
    mapping = {
        "m1": "m1",
        "m5": "m5",
        "m15": "m15",
        "m30": "m30",
        "H1": "H1",
        "D1": "D1",
    }

    if timeframe not in mapping:
        raise ValueError("Unsupported timeframe: {0}".format(timeframe))

    return mapping[timeframe]


def fetch_fxcm_candles(
    fx: Any,
    symbol: str,
    timeframe: str = "m5",
    count: int = 200
) -> List[Dict[str, float]]:
    """
    Fetch candles from ForexConnect using quotes_count.
    This version is compatible with the traceback you got:
    get_history(instrument, timeframe, date_from, date_to, quotes_count)
    """
    tf = normalize_timeframe(timeframe)

    history = fx.get_history(
        symbol,
        tf,
        None,
        None,
        count
    )

    candles: List[Dict[str, float]] = []

    for row in history:
        volume = 1.0

        if hasattr(row, "dtype") and row.dtype.names and "Volume" in row.dtype.names:
            volume = float(row["Volume"])

        candles.append(
            {
                "open": float(row["BidOpen"]),
                "high": float(row["BidHigh"]),
                "low": float(row["BidLow"]),
                "close": float(row["BidClose"]),
                "volume": volume,
            }
        )

    if not candles:
        raise ValueError("No candles returned from FXCM history feed")

    return candles