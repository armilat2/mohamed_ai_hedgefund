from forexconnect import ForexConnect, Common

USER = "D261407743"
PASSWORD = "Mz2000mz"
URL = "https://www.fxcorporate.com/Hosts.jsp"
CONNECTION = "Demo"

with ForexConnect() as fx:
    print("Connecting to FXCM...")

    fx.login(
        USER,
        PASSWORD,
        URL,
        CONNECTION
    )

    print("Connected successfully")

    accounts = fx.get_table(ForexConnect.ACCOUNTS)

    for account in accounts:
        print("Account ID:", account.account_id)
        print("Balance:", account.balance)

    fx.logout()

print("Disconnected")