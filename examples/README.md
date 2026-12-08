# TAM SAM SOM examples

The counts, annual contract values, and scenario ranges are fictional and traceable to the [synthetic market notes](synthetic-market-notes.md).

| Input | Exact CLI output |
| --- | --- |
| [Market inputs](market-inputs.json) | [Market sizing](market-sizing.md) |
| [Sensitivity inputs](sensitivity-inputs.json) | [SOM sensitivity grid](som-sensitivity.md) |

Run from the root with Python 3.9 or newer.

```sh
python3 skills/tam-sam-som/scripts/size_market.py examples/market-inputs.json
python3 skills/market-sensitivity/scripts/build_sensitivity.py examples/sensitivity-inputs.json
```

With a base price of USD 4,800 per site annually, the modeled annualized opportunities are USD 57.6M TAM, USD 14.4M SAM, and USD 864,000 SOM. The SOM base case is 180 modeled paying sites at the end of 2029. The sensitivity grid varies the endpoint count and annual price while retaining the 3,000-site SAM cap.

The installed Claude Code examples use these same synthetic input files. [Sizing run](real-run-tam-sam-som.md) · [Sensitivity run](real-run-market-sensitivity.md)
