# Suzuki Motor — Multi-Exchange Stock Analytics

**A reproducible analytics pipeline on Suzuki Motor Corporation price history across four listings: automated extraction, a documented indicator schema, descriptive and volatility analysis, and CI that regenerates every output on a schedule.**

Built as a Data Analyst portfolio project: the emphasis is on **reproducibility, a documented schema, and indicator correctness**, not on prediction.

---

## 1. Executive Summary

The same company trades in Tokyo, on India's NSE and BSE, and as an ADR over the counter. That creates a genuinely interesting analytics problem: **one business, four price series, different currencies, different sessions, and different liquidity.**

**Business question:** what does a decade of Suzuki's price history say about trend persistence, volatility regime, and the relationship between its home listing and its overseas listings?

The pipeline answers it in four stages:

1. **Extract** — pull OHLCV history per listing via `yfinance`.
2. **Standardise** — coerce to one schema with a documented column contract.
3. **Engineer** — SMA/EMA, RSI, MACD, Bollinger Bands, daily returns, annualised volatility.
4. **Analyse and report** — descriptive statistics, trend and volatility analysis, exported tables and figures.

**What makes it portfolio-grade:** the schema is documented (`data/README.md`), the pipeline is reproducible from a clean checkout, and GitHub Actions regenerates the data and analysis on a daily schedule — so the outputs are never stale screenshots.

---

## 2. Key Impact & Metrics

| Area | Outcome |
|---|---|
| Listings covered | **4** — TSE (`7269.T`), NSE (`SUZUKI.NS`), BSE (`MARUTI.BO`), OTC ADR (`SZKMY`) |
| Indicators computed | **14** — SMA 20/50/200, EMA 12/26, RSI, MACD + signal + histogram, Bollinger upper/middle/lower/width, daily return, annualised volatility |
| Schema contract | **10 raw columns**, documented field by field |
| Reproducibility | One command regenerates every CSV and figure |
| Automation | GitHub Actions on push, PR, and a **daily 00:00 UTC** schedule |
| Code quality gate | `flake8` blocking syntax errors and undefined names in CI |
| Manual work removed | Data extraction and indicator computation were manual steps; both are now scripted |

### Why the indicator schema matters

Fourteen indicators in an undocumented CSV is a trap: six months later nobody can say whether `BB_Width` is a percentage or a price difference. Every column here is defined in `data/README.md`, which turns a data file into a **data contract** — the difference between an analyst deliverable and a personal scratch file.

---

## 3. Architecture & Data Flow

```mermaid
flowchart LR
    subgraph Sources["Sources — Yahoo Finance"]
        S1[TSE: 7269.T]
        S2[NSE: SUZUKI.NS]
        S3[BSE: MARUTI.BO]
        S4[OTC ADR: SZKMY]
    end

    subgraph Extract["scripts/extract_data.py"]
        E1[yfinance download<br/>per ticker]
        E2[Coerce to schema<br/>Date · Open · High · Low · Close<br/>Volume · Dividends · Splits<br/>Ticker · Exchange]
        E3[Write data/*.csv]
    end

    subgraph Analyse["scripts/analysis.py"]
        A1[Descriptive statistics]
        A2[Trend: SMA 20/50/200<br/>EMA 12/26]
        A3[Momentum: RSI · MACD<br/>signal · histogram]
        A4[Volatility: Bollinger<br/>daily return · annualised]
        A5[Write outputs/ + images/]
    end

    subgraph Deliver
        D1[outputs/*.csv<br/>summary tables]
        D2[images/*.png<br/>charts]
        D3[notebooks/<br/>narrative EDA]
    end

    S1 & S2 & S3 & S4 --> E1 --> E2 --> E3 --> A1 & A2 & A3 & A4 --> A5 --> D1 & D2 & D3
```

### Pipeline stages

| Stage | Entry point | Input | Output |
|---|---|---|---|
| Extract | `scripts/extract_data.py` | Ticker list | `data/*.csv` (10-column schema) |
| Analyse | `scripts/analysis.py` | `data/suzuki_stock_data.csv` | `outputs/` tables, `images/` charts |
| Explore | `notebooks/suzuki_stock_analysis.ipynb` | `data/*.csv` | Narrative analysis |
| Verify | `.github/workflows/python-app.yml` | Repository | Lint + regenerated artefacts |

**Data flow, concretely:** ticker → `yfinance` OHLCV → schema coercion → indicator columns appended → descriptive and volatility summaries → CSV tables in `outputs/` and PNG charts in `images/` → uploaded as a CI artefact on every scheduled run.

---

## 4. Data Schema

Every raw file follows one documented contract:

| Column | Type | Description |
|---|---|---|
| `Date` | date | Trading date |
| `Open` | float | Opening price |
| `High` | float | Session high |
| `Low` | float | Session low |
| `Close` | float | Closing price |
| `Volume` | int | Shares traded |
| `Dividends` | float | Dividend payments |
| `Stock Splits` | float | Split events |
| `Ticker` | str | Exchange ticker |
| `Exchange` | str | Listing venue |

Processed files append `SMA_20`, `SMA_50`, `SMA_200`, `EMA_12`, `EMA_26`, `RSI`, `MACD`, `MACD_Signal`, `MACD_Histogram`, `BB_Upper`, `BB_Middle`, `BB_Lower`, `BB_Width`, `Daily_Return`, `Volatility` — each defined in [`data/README.md`](data/README.md).

**Data note:** all series are public market prices retrieved from Yahoo Finance. No personal, customer, or business records are involved. `sample_data/sample_price_history.csv` is a small 20-row sample so a reviewer can see the schema without running the extractor.

---

## 5. Repository Structure

```
suzuki-stock-analysis/
├── .github/workflows/python-app.yml  # lint + regenerate on push/PR/daily
├── data/
│   └── README.md                     # the schema contract
├── sample_data/
│   └── sample_price_history.csv      # 20-row schema sample
├── notebooks/
│   └── suzuki_stock_analysis.ipynb   # narrative EDA
├── outputs/                          # generated summary tables
├── scripts/
│   ├── extract_data.py               # yfinance extraction -> schema
│   └── analysis.py                   # statistics + indicators + charts
├── requirements.txt
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

---

## 6. Tech Stack

| Layer | Tools |
|---|---|
| Extraction | `yfinance` |
| Data manipulation | pandas, NumPy |
| Statistics | SciPy |
| Indicators | Implemented directly (SMA, EMA, RSI, MACD, Bollinger) |
| Visualisation | matplotlib, seaborn, Plotly |
| Exploration | Jupyter |
| CI/CD | GitHub Actions — `flake8` gate, scheduled regeneration |

Indicators are implemented directly rather than via a library so the definitions are visible and auditable — the same reasoning as documenting the schema.

---

## 7. Quickstart

```bash
git clone https://github.com/xaxxcfx/suzuki-stock-analysis.git
cd suzuki-stock-analysis

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env

python scripts/extract_data.py      # fetch history into data/*.csv
python scripts/analysis.py          # statistics, indicators, charts
jupyter notebook notebooks/suzuki_stock_analysis.ipynb
```

Requires network access on the first run (Yahoo Finance). Afterwards the pipeline runs offline against the cached CSVs.

---

## 8. Analysis Performed

| Analysis | Method | Question answered |
|---|---|---|
| Descriptive statistics | Mean, median, standard deviation, skew, kurtosis | What is the central behaviour of each series? |
| Trend | SMA 20/50/200, EMA 12/26, crossovers | Is the trend persistent, or regime-dependent? |
| Momentum | RSI (14), MACD with signal and histogram | Does momentum lead or lag price? |
| Volatility | Bollinger Bands and width, annualised volatility | Is risk stable, or clustered? |
| Cross-listing comparison | Returns across TSE / NSE / BSE / OTC | How closely do the listings track one another? |

---

## 9. Limitations and What I'd Do Next

| Limitation | Why it matters | Next step |
|---|---|---|
| Daily bars only | Intraday structure is invisible | Add intraday data for the TSE session |
| No currency normalisation | Four listings in different currencies are not directly comparable | Convert to one base currency using FX history |
| Indicators compare prices | MACD on raw prices is not scale-invariant | Compute on log returns |
| No statistical testing | "Trend looks persistent" is an impression | ADF stationarity test, then a formal trend test |
| No survivorship or split audit | Adjusted vs unadjusted close changes conclusions | Document the adjustment policy explicitly |
| No back-test of signals | An indicator is not a strategy | Evaluate crossovers out of sample, with costs |

---

## License

MIT — see [LICENSE](LICENSE). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).
