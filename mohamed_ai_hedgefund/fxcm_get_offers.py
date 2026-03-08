from forexconnect import ForexConnect

USER = "D261407743"
PASSWORD = "Mz2000mz"
URL = "https://www.fxcorporate.com/Hosts.jsp"
CONNECTION = "Demo"
SYMBOL = "GER30"

with ForexConnect() as fx:
    print("Connecting to FXCM...")
    fx.login(USER, PASSWORD, URL, CONNECTION)
    print("Connected successfully")

    offers = fx.get_table(ForexConnect.OFFERS)

    found = False
    for offer in offers:
        instrument = getattr(offer, "instrument", "")
        if instrument == SYMBOL:
            found = True
            print("Instrument:", instrument)
            print("Bid:", offer.bid)
            print("Ask:", offer.ask)
            print("Spread:", round(offer.ask - offer.bid, 2))
            break

    if not found:
        print(f"{SYMBOL} not found in offers table.")

    fx.logout()

print("Disconnected")