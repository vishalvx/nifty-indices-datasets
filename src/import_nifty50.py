import pandas as pd

def main():
    input_path = "../internal/data/nifty50_weights.csv"
    output_path = "datasets/nifty50_weights.csv"
    
    df = pd.read_csv(input_path)
    # DATE column remains unchanged, convert other columns to binary 0/1
    for col in df.columns:
        if col != 'DATE':
            df[col] = df[col].apply(lambda x: 1.0 if float(x) > 0.0 else 0.0)
            
    df.to_csv(output_path, index=False)
    print(f"Imported and formatted Nifty 50 to binary weights at {output_path}")

if __name__ == "__main__":
    main()
