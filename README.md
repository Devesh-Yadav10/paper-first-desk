# Paper-First Desk

Deterministic, standard-library-only Python tools for testing trading
strategies **honestly** — before any real money is involved.

Most backtests lie: fees and slippage are ignored, every failed trial is
quietly forgotten, and a strategy that got lucky on 12 trades gets called
"proven". This toolkit is built to make that harder:

- **Every trial is logged.** The Judge's pass mark rises with the number of
  trials you have run, so cherry-picking the best of 50 attempts stops
  working.
- **Costs are mandatory.** Backtests charge fees and slippage on both sides
  and trade on the next bar, not the bar that produced the signal.
- **Minimum evidence.** A strategy needs at least 100 trades, a t-statistic
  that beats the trial-adjusted pass mark, and a Sharpe ratio that beats
  buy-and-hold after costs before it can pass.
- **Paper only, by design.** The script refuses live mode. There is no
  broker/exchange order code in this repository and no API keys anywhere.
- **Data is checked first.** Outliers and disagreements between two data
  sources block the pipeline instead of silently corrupting results.

> **This is a research and education tool, not financial advice.** Nothing
> here is a recommendation to trade anything. Passing these gates does not
> mean a strategy will make money; failing them is the normal outcome, and
> that is the point.

## Install

No dependencies. Python 3.10+ standard library only.

```bash
git clone https://github.com/lizapuspa/paper-first-desk.git
cd paper-first-desk
python3 -m unittest discover -s tests -v   # verify your copy
```

## Quick start (synthetic demo data)

`examples/synthetic_prices.csv` is generated demo data (800 daily bars,
symbol `DEMO`). It proves the code runs; it proves nothing about any market.

```bash
python3 scripts/desk.py check-data examples/synthetic_prices.csv
python3 scripts/desk.py regime examples/synthetic_prices.csv
python3 scripts/desk.py backtest examples/synthetic_prices.csv --strategy trend
python3 scripts/desk.py judge --t-stat 1.2 --trials 12 --sharpe 0.9 \
    --buyhold-sharpe 0.7 --trades 116
```

Every command prints JSON. Exit code `0` means pass/ok, `2` means
blocked/rejected — so the tools compose in shell scripts and CI.

## Commands

| Command | What it does |
|---|---|
| `init --project DIR` | Create a paper project (config, trial log, reports) |
| `check-data CSV [--second CSV]` | Validate price data; flag outliers and source disagreements |
| `regime CSV` | Volatility regime and suggested position size |
| `backtest CSV --strategy trend\|reversal\|buyhold` | Walk-forward backtest with fees/slippage (`buyhold` is the baseline); `--log-trial` records the attempt |
| `judge ...` | Trial-adjusted verdict: pass only with enough trades and evidence |
| `allocate CSV` | Correlation-aware allocation with a per-strategy cap |
| `guard` / `paper-order` | Risk checks (daily loss, drawdown, kill switch) and idempotent paper fills |
| `auditor` | Compare paper results against backtest expectations (gap score) |
| `brief --project DIR` | Generate a Markdown status brief |

`scripts/fetch_crypto.py` optionally downloads daily candles from public,
no-key endpoints (Binance Vision / Kraken) for use as input CSVs. Check the
terms of any data source before redistributing its data; no market data is
bundled in this repository.

## The gates

See [docs/gates.md](docs/gates.md) for the full gate list: data → idea →
test → judge → allocation → paper → audit. There is deliberately no
"go live" gate in this project. See the [worked rejected verdict](docs/reading-a-verdict.md)
for an example of interpreting the Judge output.

## Limitations

- Daily-bar, long-only example strategies (trend, reversal) — bring your own
  ideas; the value is the judging, not the strategies.
- Risk defaults in `templates/config.json` are placeholders/conventions,
  not advice. Set your own.
- Backtests cannot prove future performance. Survivorship bias, regime
  change, and data errors remain your problem; the gates only catch the
  common self-deceptions.

## Contributing

Issues and pull requests welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Especially useful: new data-quality checks, additional example strategies
with tests, and documentation fixes.

## License

MIT — see [LICENSE](LICENSE).
