# Card Cashback Net Calculator

信用卡返现净收益计算器：扣除返现上限和货币转换费后，算出真实净返现率。

An "8% cashback" headline can be worth much less — or even negative —
once a monthly cap and a foreign-transaction fee apply. This tool shows
the net figure before you spend.

## Usage

No dependencies; Python 3.10+.

    python3 cashback.py --spend 10000 --rate 8 --cap 200 --fx-fee 3 --currency HKD

    Spend:            10,000.00 HKD
    Gross cashback:   200.00 HKD (cap reached)
    Fees:             300.00 HKD
    Net cashback:     -100.00 HKD
    Net rate:         -1.00%

## Tests

    python3 -m unittest test_cashback

## License

MIT
