from typing import Dict, Any, List
from datetime import datetime

try:
    from zoneinfo import ZoneInfo
except ImportError:
    from backports.zoneinfo import ZoneInfo

from utils.config_loader import load_json
from utils.session_filter import SessionFilter
from indicators.ema import calculate_ema_series
from indicators.atr import calculate_atr_from_candles
from indicators.vwap import calculate_vwap_from_candles
from data.fxcm_live_feed import get_live_offer
from data.fxcm_feed import fetch_fxcm_candles
from execution.fxcm_client import FXCMClient


def get_sample_candles() -> List[Dict[str, float]]:
    return [
        {"open": 23610.0, "high": 23622.0, "low": 23598.0, "close": 23618.0, "volume": 120},
        {"open": 23618.0, "high": 23635.0, "low": 23612.0, "close": 23630.0, "volume": 140},
        {"open": 23630.0, "high": 23648.0, "low": 23625.0, "close": 23644.0, "volume": 150},
        {"open": 23644.0, "high": 23655.0, "low": 23632.0, "close": 23636.0, "volume": 135},
        {"open": 23636.0, "high": 23650.0, "low": 23628.0, "close": 23646.0, "volume": 160},
        {"open": 23646.0, "high": 23662.0, "low": 23640.0, "close": 23658.0, "volume": 170},
        {"open": 23658.0, "high": 23670.0, "low": 23650.0, "close": 23664.0, "volume": 180},
        {"open": 23664.0, "high": 23678.0, "low": 23656.0, "close": 23672.0, "volume": 175},
        {"open": 23672.0, "high": 23690.0, "low": 23668.0, "close": 23684.0, "volume": 190},
        {"open": 23684.0, "high": 23696.0, "low": 23674.0, "close": 23680.0, "volume": 165},
        {"open": 23680.0, "high": 23692.0, "low": 23670.0, "close": 23676.0, "volume": 155},
        {"open": 23676.0, "high": 23688.0, "low": 23660.0, "close": 23668.0, "volume": 150},
        {"open": 23668.0, "high": 23682.0, "low": 23658.0, "close": 23674.0, "volume": 145},
        {"open": 23674.0, "high": 23695.0, "low": 23670.0, "close": 23690.0, "volume": 185},
        {"open": 23690.0, "high": 23705.0, "low": 23684.0, "close": 23700.0, "volume": 210},
        {"open": 23700.0, "high": 23718.0, "low": 23694.0, "close": 23712.0, "volume": 220},
        {"open": 23712.0, "high": 23728.0, "low": 23706.0, "close": 23720.0, "volume": 225},
        {"open": 23720.0, "high": 23736.0, "low": 23712.0, "close": 23726.0, "volume": 215},
        {"open": 23726.0, "high": 23742.0, "low": 23718.0, "close": 23734.0, "volume": 230},
        {"open": 23734.0, "high": 23748.0, "low": 23724.0, "close": 23740.0, "volume": 240},
        {"open": 23740.0, "high": 23754.0, "low": 23732.0, "close": 23746.0, "volume": 250},
    ]


def load_candles() -> List[Dict[str, float]]:
    fxcm_config = load_json("fxcm_config.json")

    if not fxcm_config.get("use_live_fxcm_data", False):
        return get_sample_candles()

    with FXCMClient() as client:
        return fetch_fxcm_candles(
            fx=client.fx,
            symbol=fxcm_config["symbol"],
            timeframe=fxcm_config["timeframe"],
            count=fxcm_config["candle_count"],
        )


def resolve_market_datetime(
    sessions_config: Dict[str, Any],
    fxcm_config: Dict[str, Any]
) -> datetime:
    market_tz = ZoneInfo(sessions_config["market_reference_timezone"])

    if fxcm_config.get("test_mode", False):
        test_dt = datetime.strptime(
            fxcm_config["test_datetime_berlin"],
            "%Y-%m-%d %H:%M:%S"
        )
        return test_dt.replace(tzinfo=market_tz)

    return datetime.now(market_tz)


def get_market_data() -> Dict[str, Any]:
    sessions_config = load_json("sessions.json")
    session_filter = SessionFilter(sessions_config)
    fxcm_config = load_json("fxcm_config.json")

    now_berlin = resolve_market_datetime(sessions_config, fxcm_config)
    detected_session = session_filter.classify_session(now_berlin)

    candles = load_candles()

    closes = [c["close"] for c in candles]

    ema_9 = calculate_ema_series(closes, 9)
    ema_21 = calculate_ema_series(closes, 21)
    atr = calculate_atr_from_candles(candles, 14)
    vwap = calculate_vwap_from_candles(candles)

    last_candle = candles[-1]

    # السعر الافتراضي من آخر شمعة
    bid = round(last_candle["close"] - 1.0, 2)
    ask = round(last_candle["close"] + 1.0, 2)
    spread = round(ask - bid, 2)

    data_source = "SAMPLE"

    # إذا كان live FXCM مفعل نستخدم bid/ask الحقيقي
    if fxcm_config.get("use_live_fxcm_data", False):
        live_offer = get_live_offer(fxcm_config["symbol"])
        bid = live_offer["bid"]
        ask = live_offer["ask"]
        spread = live_offer["spread"]
        data_source = "FXCM LIVE"

    mid = round((bid + ask) / 2, 2)

    print("Berlin time:", now_berlin.strftime("%Y-%m-%d %H:%M:%S"))
    print("Detected session:", detected_session)
    print("Data source:", data_source)
    print("Test mode:", fxcm_config.get("test_mode", False))
    print("Price:", last_candle["close"])
    print("Bid:", bid)
    print("Ask:", ask)
    print("VWAP:", round(vwap, 2))
    print("EMA 9:", round(ema_9, 2))
    print("EMA 21:", round(ema_21, 2))
    print("ATR:", round(atr, 2))
    print("Spread:", spread)

    return {
        "symbol": fxcm_config["symbol"],
        "instrument_name": "DAX Index CFD",
        "timeframe": fxcm_config["timeframe"],
        "timestamp": now_berlin.isoformat(),
        "session": detected_session,
        "market_status": "open" if detected_session != "closed" else "closed",
        "data_source": data_source,
        "candles": candles,
        "open": last_candle["open"],
        "high": last_candle["high"],
        "low": last_candle["low"],
        "close": last_candle["close"],
        "bid": bid,
        "ask": ask,
        "spread": spread,
        "mid": mid,
        "vwap": vwap,
        "ema_9": ema_9,
        "ema_21": ema_21,
        "atr": atr
    }