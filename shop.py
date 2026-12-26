"""Seeded demo shop code with one labelled bug (Hack-mas demo fixture)."""


def apply_discount(price, percent):
    """Return price after percent% off. BUG: percent not scaled."""
    return round(price * (1 - percent / 100), 2)


def total_with_tax(price, tax_percent=18):
    return round(price * (1 + tax_percent / 100), 2)
