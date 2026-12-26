import argparse

from display import format_cents
from pricing import shipping_cents


def quote(subtotal_cents: int) -> str:
    fee = shipping_cents(subtotal_cents)
    total = subtotal_cents + fee
    return f"shipping={format_cents(fee)} total={format_cents(total)}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quote a parcel in yuan.")
    parser.add_argument("subtotal_cents", type=int)
    args = parser.parse_args()
    print(quote(args.subtotal_cents))
