import os
import pandas as pd

def main():
    datasets = [
        "nifty50_weights.csv",
        "niftymidcap50_weights.csv",
        "niftysmallcap50_weights.csv",
        "nifty500momentum50_weights.csv"
    ]
    
    for ds in datasets:
        path = os.path.join("datasets", ds)
        assert os.path.exists(path), f"File {ds} is missing!"
        df = pd.read_csv(path)
        assert len(df) > 0, f"File {ds} is empty!"
        assert df.columns[0] == "DATE", f"First column in {ds} is not DATE!"
        print(f"Verified {ds} - rows: {len(df)}, columns: {len(df.columns)}")

if __name__ == "__main__":
    main()
