#!/usr/bin/env python3
"""Calculate net credit-card cashback after caps and fees.

A headline "8% cashback" can be worth far less once a monthly cap and a
foreign-transaction fee are applied. This tool shows the net rate.

Example:
    python3 cashback.py --spend 10000 --rate 8 --cap 200 --fx-fee 3
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Cashback:
    spend: float
    gross: float
    fees: float
    capped: bool

    @property
    def net(self) -> float:
        return self.gross - self.fees

    @property
    def net_rate_percent(self) -> float:
        return self.net / self.spend * 100 if self.spend else 0.0


def calculate(
    spend: float,
    rate_percent: float,
    cap: float | None = None,
    fx_fee_percent: float = 0.0,
    fixed_fee: float = 0.0,
) -> Cashback:
    if spend <= 0:
        raise ValueError("spend must be positive")
    if rate_percent < 0 or fx_fee_percent < 0 or fixed_fee < 0:
        raise ValueError("rates and fees cannot be negative")
    if cap is not None and cap < 0:
        raise ValueError("cap cannot be negative")
    uncapped = spend * rate_percent / 100
    gross = min(uncapped, cap) if cap is not None else uncapped
    fees = spend * fx_fee_percent / 100 + fixed_fee
    return Cashback(spend=spend, gross=gross, fees=fees,
                    capped=gross < uncapped)


def format_report(result: Cashback, currency: str = "") -> str:
    unit = f" {currency}" if currency else ""
    lines = [
        f"Spend:            {result.spend:,.2f}{unit}",
        f"Gross cashback:   {result.gross:,.2f}{unit}"
        + (" (cap reached)" if result.capped else ""),
        f"Fees:             {result.fees:,.2f}{unit}",
        f"Net cashback:     {result.net:,.2f}{unit}",
        f"Net rate:         {result.net_rate_percent:.2f}%",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Net cashback after caps and fees.")
    parser.add_argument("--spend", type=float, required=True)
    parser.add_argument("--rate", type=float, required=True,
                        help="headline cashback rate in percent")
    parser.add_argument("--cap", type=float, default=None,
                        help="cashback cap for the period")
    parser.add_argument("--fx-fee", type=float, default=0.0,
                        help="foreign-transaction fee in percent")
    parser.add_argument("--fixed-fee", type=float, default=0.0)
    parser.add_argument("--currency", default="")
    args = parser.parse_args()
    result = calculate(args.spend, args.rate, cap=args.cap,
                       fx_fee_percent=args.fx_fee,
                       fixed_fee=args.fixed_fee)
    print(format_report(result, currency=args.currency))


if __name__ == "__main__":
    main()
