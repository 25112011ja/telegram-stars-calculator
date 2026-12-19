#!/usr/bin/env python3
"""CLI Telegram Stars Price & Store Fee Calculator (USD / EUR / UAH / RUB)."""

import argparse

STORE_USD_PER_STAR = 0.02
DIRECT_USD_PER_STAR = 0.015
RATES = {"USD": 1.0, "EUR": 0.93, "UAH": 41.8, "RUB": 98.0}


def calc(stars: int) -> dict:
    store_usd = stars * STORE_USD_PER_STAR
    direct_usd = stars * DIRECT_USD_PER_STAR
    save_usd = store_usd - direct_usd
    return {
        "stars": stars,
        "store": {k: round(store_usd * v, 2) for k, v in RATES.items()},
        "direct": {k: round(direct_usd * v, 2) for k, v in RATES.items()},
        "savings": {k: round(save_usd * v, 2) for k, v in RATES.items()},
        "savings_pct": round((save_usd / store_usd) * 100.0, 1) if store_usd else 0.0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate Telegram Stars price & mobile store fee savings.")
    parser.add_argument("stars", type=int, nargs="?", default=500, help="Number of Telegram Stars (default: 500)")
    args = parser.parse_args()
    res = calc(max(1, args.stars))
    print(f"Telegram Stars Calculator ({res['stars']} ⭐)")
    print(f"  App Store / Google Play : ${res['store']['USD']:.2f} | €{res['store']['EUR']:.2f} | {res['store']['UAH']:.0f} ₴ | {res['store']['RUB']:.0f} ₽")
    print(f"  Direct Gateway (@user)  : ${res['direct']['USD']:.2f} | €{res['direct']['EUR']:.2f} | {res['direct']['UAH']:.0f} ₴ | {res['direct']['RUB']:.0f} ₽")
    print(f"  Estimated Savings       : ${res['savings']['USD']:.2f} (~{res['savings_pct']}%)")
    print("  Live Web Calculator     : https://stars-redirect-bot.mamkincase-worker.workers.dev/stars-calculator?s=s8_gh_calc")


if __name__ == "__main__":
    main()
