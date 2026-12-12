"""Three hand-written examples for the assignment."""

CASES = [
    {
        "name": "supported",
        "reference": "Customers may return unused items within 30 days of delivery.",
        "answer": "Customers may return unused items within 30 days of delivery.",
        "expected": "supported",
    },
    {
        "name": "unsupported addition",
        "reference": "Customers may return unused items within 30 days of delivery.",
        "answer": "Customers may return unused items within 30 days of delivery. Return shipping is free.",
        "expected": "unsupported",
    },
    {
        "name": "partial claim",
        "reference": "Customers may return unused items within 30 days of delivery.",
        "answer": "Customers may return unused items within 30 days for a full refund.",
        "expected": "partial",
    },
]
