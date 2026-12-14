#!/usr/bin/env python3
"""Regional AI Subscription Monthly Cost Calculator (CNY Reference)."""

RATES_TO_CNY = {
    "USD": 7.25,
    "PHP": 0.125,
    "CLP": 0.0076,
    "EGP": 0.145,
}

PLANS = [
    ("ChatGPT Plus (US)", "USD", 20.0),
    ("ChatGPT Plus (PH)", "PHP", 1100.0),
    ("ChatGPT Plus (CL)", "CLP", 19900.0),
    ("ChatGPT Go (EG)", "EGP", 250.0),
    ("ChatGPT Pro 100 (US)", "USD", 100.0),
    ("ChatGPT Pro 200 (US)", "USD", 200.0),
    ("Claude Pro (US)", "USD", 20.0),
    ("SuperGrok (US)", "USD", 30.0),
]


def calc_cny(currency: str, amount: float) -> float:
    return round(amount * RATES_TO_CNY[currency], 2)


def main() -> None:
    print(f"{'Plan':<24} {'Origin Price':<14} {'Est. CNY/mo':>10}")
    print("-" * 52)
    for name, cur, amt in PLANS:
        cny = calc_cny(cur, amt)
        print(f"{name:<24} {amt:>8.2f} {cur:<4} {cny:>10.2f}")


if __name__ == "__main__":
    main()
