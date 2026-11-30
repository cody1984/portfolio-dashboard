# Perpetual Portfolio Dashboard

Static, mobile-friendly portfolio dashboard hosted on **GitHub Pages**:

- **CMC Invest Confirmations CSV import** (Individual structure, auto-dedup, `DGPR` → `DFA0590AU` mapping)
- **Automatic daily prices** via a GitHub Action that writes `prices.json`; tap **↻ Refresh Prices** on any device
- **Manual-only secret GitHub Gist sync** (never scans your account; portfolio data is never committed here)

## Repository layout

| File | Purpose |
|---|---|
| `index.html` | Complete self-contained dashboard (HTML/CSS/JS) |
| `fetch_prices.py` | Fetches ASX ETF prices (Yahoo Finance) and writes `prices.json` |
| `.github/workflows/update-prices.yml` | Runs `fetch_prices.py` on weekdays after the ASX close and commits `prices.json` |
| `prices.json` | Created automatically by the workflow on its first run |

## Setup

### 1. GitHub Pages
1. Commit all files to `main`.
2. **Settings → Pages** → Source: **Deploy from a branch** (`main` / `/ (root)`).

### 2. Automatic prices (no GOOGLEFINANCE needed)
The workflow runs at 07:00 UTC on weekdays (after the ASX close) and can be run
manually anytime from the **Actions** tab → **Update prices** → **Run workflow**.
In the dashboard, **↻ Refresh Prices** reads `prices.json` from the site itself.

Covered tickers: DACE, DAVA, DGCE, DGVA, DGSM, AVSV, DGPR (DFA0590AU), DSEM.
Note: very new listings (e.g. DSEM, listed 18 Nov 2026) may be skipped by the data
provider until coverage begins - enter those prices inline in the Holdings tab.

### 3. CMC Invest CSV import
1. In CMC Invest: **Account → Confirmations → Advanced Search** (since inception), export as **CSV**.
2. In the dashboard: **Import CMC CSV**. Buys are tagged Individual (Personal); duplicates are skipped on re-import.

### 4. Multi-device sync (secret Gist)
On the first device: **☁ Sync** → paste a classic token (`gist` scope) → leave Gist ID blank → **Save & Connect** → confirm create → **Copy** the gist ID.
On every other device: same token + paste the gist ID → **Save & Connect**.

## Sleeves

| Ticker | Sleeve | Target |
|---|---|---|
| DACE | AU Core Equity (Super) | 12% |
| DAVA | AU Value (Super) | 8% |
| DGCE | Global Core Equity | 28% |
| DGVA | Global Value | 18% |
| DGSM | Global Small Co | 9% |
| AVSV | Global Small Value | 5% |
| DFA0590AU (ASX: DGPR) | Global High Profitability | 11% |
| DSEM | Emerging Markets Sustainability | 8% |
| CASH | Operating Cash Buffer | 1% |

DFA0107AU (Emerging Markets Value, unlisted registry) is kept as a 0% legacy row so any
existing holdings still display; the ASX-listed go-forward EM sleeve is DSEM.
