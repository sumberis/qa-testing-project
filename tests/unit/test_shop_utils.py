import pytest
from src.shop_utils import apply_discount, calculate_shipping, calculate_subtotal


@pytest.fixture
def sample_cart():
    """Provide a sample shopping cart fixture for unit tests."""
    return [
        {"name": "Sauce Labs Backpack", "price": 29.99, "quantity": 1},
        {"name": "Sauce Labs Bike Light", "price": 9.99, "quantity": 2},
    ]


def test_calculate_subtotal_with_valid_cart(sample_cart):
    assert calculate_subtotal(sample_cart) == 49.97


def test_calculate_subtotal_empty_cart():
    assert calculate_subtotal([]) == 0.0


@pytest.mark.parametrize(
    "amount, discount, expected",
    [
        (100.0, 0, 100.0),
        (100.0, 20, 80.0),
        (50.0, 50, 25.0),
        (80.0, 100, 0.0),
    ],
)
def test_apply_discount_various_rates(amount, discount, expected):
    assert apply_discount(amount, discount) == expected


def test_apply_discount_invalid_percentage_raises_error():
    with pytest.raises(ValueError, match="Discount percentage"):
        apply_discount(100.0, -10)
    with pytest.raises(ValueError, match="Discount percentage"):
        apply_discount(100.0, 150)


def test_calculate_shipping_threshold():
    assert calculate_shipping(49.99) == 10.0
    assert calculate_shipping(50.00) == 0.0
