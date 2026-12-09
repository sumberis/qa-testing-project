def calculate_subtotal(items: list[dict]) -> float:
    """Calculate the subtotal (price * quantity) of items in the cart."""
    if not items:
        return 0.0
    total = 0.0
    for item in items:
        if item["price"] < 0 or item["quantity"] < 0:
            raise ValueError("Price and quantity cannot be negative.")
        total += item["price"] * item["quantity"]
    return round(total, 2)


def apply_discount(amount: float, discount_percent: float) -> float:
    """Apply a percentage discount to an amount. Raises ValueError if invalid."""
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Discount percentage must be between 0 and 100.")
    discounted = amount * (1 - discount_percent / 100)
    return round(discounted, 2)


def calculate_shipping(subtotal: float) -> float:
    """Return free shipping for orders >= $50, otherwise $10."""
    if subtotal < 0:
        raise ValueError("Subtotal cannot be negative.")
    if subtotal == 0:
        return 0.0
    return 0.0 if subtotal >= 50.0 else 10.0
