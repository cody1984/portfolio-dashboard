# Perpetual Portfolio Dashboard

Static, mobile-friendly portfolio dashboard hosted on **GitHub Pages**, with:
- **CMC Invest Confirmations CSV import** (Individual / Personal structure, automatic deduplication, `DGPR` → `DFA0590AU` mapping)
- **On-request daily price refresh** via a published Google Sheet CSV
- **Manual-only secret GitHub Gist sync** (no account-wide gist scanning; portfolio data is never committed to this repo)

## Repository files

- `index.html` — complete self-contained dashboard (HTML, CSS, JS)
- `README.md` — setup and usage notes

## Setup

### 1. GitHub Pages
1. Push `index.html` to your repository's `main` branch.
2. In **Settings → Pages**, set Source to **Deploy from a branch** (`main` / `/ (root)`).

### 2. Google Sheet Price Feed (prices only — no personal holdings)
Create a Google Sheet with two columns:

| Ticker | Price |
|---|---|
| `DACE` | `=GOOGLEFINANCE("ASX:DACE","price")` |
| `DAVA` | `=GOOGLEFINANCE("ASX:DAVA","price")` |
| `DGCE` | `=GOOGLEFINANCE("ASX:DGCE","price")` |
| `DGVA` | `=GOOGLEFINANCE("ASX:DGVA","price")` |
| `DGSM` | `=GOOGLEFINANCE("ASX:DGSM","price")` |
| `AVSV` | `=GOOGLEFINANCE("ASX:AVSV","price")` |
| `DGPR` | `=GOOGLEFINANCE("ASX:DGPR","price")` |
| `DFA0107AU` | *(enter latest unit price manually)* |

Go to **File → Share → Publish to web**, choose **Comma-separated values (.csv)**, copy the URL, and paste it into **☁ Sync & Feed** in the dashboard.

### 3. CMC Invest CSV Import
1. In CMC Invest, open **Account → Confirmations → Advanced Search** (since inception) and export as **CSV**.
2. Tap **Import CMC CSV** in the dashboard. Duplicates are skipped automatically on future imports.
