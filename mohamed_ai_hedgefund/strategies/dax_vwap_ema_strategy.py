class DaxVWAPEMAStrategy:
    name = "dax_vwap_ema"

    def description(self) -> str:
        return "DAX intraday strategy using VWAP + EMA 9/21 with session filters"