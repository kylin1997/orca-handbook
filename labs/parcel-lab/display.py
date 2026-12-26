def format_cents(amount: int) -> str:
    """Render a non-negative amount in cents as yuan."""
    if amount < 0:
        raise ValueError("negative amount")
    yuan, cents = divmod(amount, 100)
    return f"{yuan}.{cents}"
