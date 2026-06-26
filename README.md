# Nifty Historical Index Constituents Dataset

Reconstructed historical constituent datasets for prominent Nifty indices. This repository is designed to facilitate survivorship bias-free backtesting on Indian equity strategies.

> **Disclaimer**: This project is for educational, academic, and backtesting research purposes only. All index names, trademarks, and raw data are properties of NSE Indices Limited / National Stock Exchange of India. The datasets contained herein are equal-weighted or binary approximations reconstructed from public press releases and historical circulars. They do not constitute official financial data feeds or investment advice.

## Supported Indices & Timeframes

- **Nifty 50** (`nifty50`): Reconstructed from 2008 to present (monthly).
- **Nifty Midcap 50** (`niftymidcap50`): Reconstructed from 2019 to present (monthly).
- **Nifty Smallcap 50** (`niftysmallcap50`): Reconstructed from 2019 to present (monthly).
- **Nifty500 Momentum 50** (`nifty500momentum50`): Reconstructed from June 4, 2024 to present (monthly).

## Weights Representation
All datasets use binary indicators (`1.0` if the stock is an active constituent during that month, `0.0` otherwise) to maintain format compatibility and avoid republishing proprietary weighting percentages.

## Setup & Usage

### 1. Install Dependencies
Create a virtual environment and install requirements:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Generate Datasets
Run the processing scripts to parse raw changes and reconstruct the monthly binary weights:
```bash
# Parse raw txt files into intermediate JSON rebalances
python src/parse_constituents.py

# Reconstruct monthly binary weights CSVs under datasets/
python src/generate_weights_csv.py

# Verify the output datasets
python src/verify_datasets.py
```

## Source References
Reconstitution data is compiled from official media releases published on [Nifty Indices](https://www.niftyindices.com/resources/press-releases) and exchange circulars on [NSE India](https://www.nseindia.com/).

