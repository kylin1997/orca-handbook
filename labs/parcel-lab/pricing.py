def shipping_cents(subtotal_cents: int) -> int:
    """Return shipping in cents for a non-negative subtotal."""
    if subtotal_cents < 0:
        raise ValueError("negative subtotal")
    return 0 if subtotal_cents > 10_000 else 600
