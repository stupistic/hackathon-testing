def format_currency(amount_cents: int, currency: str = "USD") -> str:
    """Format an integer cent amount as a display string, e.g. 1050 -> '$10.50'."""
    symbol = {"USD": "$", "EUR": "€", "GBP": "£"}.get(currency, "")
    return f"{symbol}{amount_cents / 100:.2f}"
