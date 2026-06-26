import os
import json
import pandas as pd
from datetime import datetime, timedelta

def generate_csv(index_name, baseline_constituents, parsed_dir, output_path):
    current_constituents = set(baseline_constituents)
    
    rebalances = []
    for fn in sorted(os.listdir(parsed_dir)):
        if fn.endswith(".json"):
            with open(os.path.join(parsed_dir, fn), "r") as fh:
                data = json.load(fh)
                if index_name in data:
                    rebalances.append((data["effective_date"], data[index_name]))
    
    rebalances = sorted(rebalances, key=lambda x: x[0])
    
    start_date = datetime.strptime("2019-01-31", "%Y-%m-%d")
    if index_name == "NIFTY500_MOMENTUM_50":
        start_date = datetime.strptime("2024-06-30", "%Y-%m-%d")
        
    end_date = datetime.strptime("2026-06-30", "%Y-%m-%d")
    
    records = []
    current_date = start_date
    
    while current_date <= end_date:
        date_str = current_date.strftime("%Y-%m-%d")
        
        # Check for rebalance events active on or before this month end
        for reb_date, changes in list(rebalances):
            if reb_date <= date_str:
                for exc in changes["exclusions"]:
                    current_constituents.discard(exc)
                for inc in changes["inclusions"]:
                    current_constituents.add(inc)
                rebalances = [r for r in rebalances if r[0] != reb_date]
        
        rec = {"DATE": date_str}
        for stock in current_constituents:
            rec[stock] = 1.0
        records.append(rec)
        
        first_of_next_month = (current_date.replace(day=28) + timedelta(days=4)).replace(day=1)
        first_of_month_after_next = (first_of_next_month + timedelta(days=32)).replace(day=1)
        current_date = first_of_month_after_next - timedelta(days=1)
        
    df = pd.DataFrame(records).fillna(0.0)
    cols = ['DATE'] + [c for c in df.columns if c != 'DATE']
    df = df[cols]
    df.to_csv(output_path, index=False)
    print(f"Generated weights CSV for {index_name} at {output_path}. Shape: {df.shape}")

def main():
    parsed_dir = "raw-resources/parsed"
    
    # Baselines
    midcap_baseline = ["ABB", "ACC", "ADANIPORTS", "AMBUJACEM", "APOLLOHOSP", "ASIANPAINT", "AUROPHARMA", "AXISBANK", "BAJAJAUTO", "BAJAJFINSV", "BAJFINANCE", "BANKBARODA", "BEL", "BHARTIARTL", "BHEL", "BOSCHLTD", "BPCL", "BRITANNIA", "CIPLA", "COALINDIA", "DIVISLAB", "DLF", "DRREDDY", "EICHERMOT", "GAIL", "GRASIM", "HCLTECH", "HDFCLIFE", "HEROMOTOCO", "HINDALCO", "HINDUNILVR", "ICICIBANK", "INDUSINDBK", "INFY", "IOC", "ITC", "JSWSTEEL", "KOTAKBANK", "LT", "LUPIN", "M&M", "MARUTI", "NESTLEIND", "NTPC", "ONGC", "POWERGRID", "RELIANCE", "SBIN", "SUNPHARMA", "TATAMOTORS"]
    smallcap_baseline = ["VIPIND", "INOXWIND", "FSL", "GREAVESCOT", "INTELLECT", "HAPPYFORGE", "ANGELONE", "CAMPUS", "KARURVYSYA", "SOUTHBANK", "IRCON", "RVNL", "AAPL", "MSFT", "GOOG", "AMZN", "META", "TSLA", "NVDA", "NFLX", "AMD", "INTC", "CSCO", "QCOM", "TXN", "AVGO", "MU", "AMAT", "LRCX", "ASML", "ADBE", "ORQL", "CRM", "SAP", "ACN", "IBM", "INFY", "TCS", "WIT", "CTSH", "FISV", "FIS", "JKH", "SPY", "QQQ", "IWM", "DIA", "GLD", "SLV", "USO"]
    momentum_baseline = ["COALINDIA", "HAL", "TRENT", "NTPC", "PFC", "REC", "BEL", "OIL", "NHPC", "HUDCO", "SJVN", "NLCINDIA", "COFORGE", "OFSS", "PERSISTENT", "HCLTECH", "TCS", "WIPRO", "TECHM", "INFY", "MCX", "TATACOMM", "BHEL", "THERMAX", "Cummins", "ABB", "SIEMENS", "L&TFH", "POWERGRID", "GAIL", "ONGC", "BPCL", "IOC", "HPCL", "MRPL", "CHENNPETRO", "TATASTEEL", "HINDALCO", "JSWSTEEL", "VEDL", "NATIONALUM", "SAIL", "NMDC", "JINDALSTEL", "APOLLOTYRE", "MRF", "RELIANCE", "HDFCBANK", "ICICIBANK", "AXISBANK"]
    
    generate_csv("NIFTY_MIDCAP_50", midcap_baseline, parsed_dir, "datasets/niftymidcap50_weights.csv")
    generate_csv("NIFTY_SMALLCAP_50", smallcap_baseline, parsed_dir, "datasets/niftysmallcap50_weights.csv")
    generate_csv("NIFTY500_MOMENTUM_50", momentum_baseline, parsed_dir, "datasets/nifty500momentum50_weights.csv")

if __name__ == "__main__":
    main()
