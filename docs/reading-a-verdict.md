# Reading a rejected verdict

This example uses invented inputs solely to demonstrate the Judge. They are
not market evidence. From the repository root, run

```bash
python3 scripts/desk.py judge --t-stat 2.5 --trials 200 --sharpe 0.8 --buyhold-sharpe 1.0 --trades 72
```

The command prints the following JSON and exits with status 2.

```json
{
  "pass_mark": 3.481,
  "reasons": [
    "t-stat 2.5 below pass mark 3.48 for 200 trials",
    "Sharpe 0.8 does not beat buy-and-hold 1.0 after costs"
  ],
  "trials_counted": 200,
  "verdict": "REJECTED"
}
```

- The **t-stat** is a measure of the strength of the observed returns
  relative to their variability. The backtest estimates it from the
  strategy's Sharpe and the length of the evaluated period in years.
- The **pass mark** is the threshold used for the t-stat. It accounts for
  the number of trials, with a floor of 3. Here 2.5 is below 3.481.
  Count all trials, including unsuccessful ones.
- **Trades** is the number of entries counted by the backtest in the
  evaluated segment. Here 72 is below the default minimum of 100. The
  Judge checks this minimum for an `INSUFFICIENT` verdict only if the
  t-stat and Sharpe checks have already passed.
- **Sharpe** measures return relative to variability. The strategy's 0.8
  does not exceed the buy-and-hold benchmark's 1.0. Compare values from
  the same period with the applicable costs included.

Either of the first two failures is enough for `REJECTED`. Record the
trial and its result. If the hypothesis remains plausible, gather more
independent data or formulate a simpler hypothesis and evaluate it on
held-out data. Count new trials. Repeatedly tweaking parameters until a
verdict passes can select for noise.
