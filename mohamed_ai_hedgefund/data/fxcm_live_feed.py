from typing import Dict, Any
from forexconnect import ForexConnect

USER = "D261407743"
PASSWORD = "Mz2000mz"
URL = "https://www.fxcorporate.com/Hosts.jsp"
CONNECTION = "Demo"
SYMBOL = "GER30"


def get_live_offer(symbol: str = SYMBOL) -> Dict[str, Any]:
    with ForexConnect() as fx:
        fx.login(USER, PASSWORD, URL, CONNECTION)

        offers = fx.get_table(ForexConnect.OFFERS)

        for offer in offers:
            instrument = getattr(offer, "instrument", "")
            if instrument == symbol:
                bid = float(offer.bid)
                ask = float(offer.ask)

                return {
                    "symbol": instrument,
                    "bid": bid,
                    "ask": ask,
                    "spread": round(ask - bid, 2),
                    "mid": round((bid + ask) / 2, 2),
                }

        raise ValueError(f"Symbol {symbol} not found in FXCM offers table.")