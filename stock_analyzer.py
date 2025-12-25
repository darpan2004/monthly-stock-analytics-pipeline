import pandas as pd
import os
import numpy as np

def load_data(file_path):
    print(f"Loading data from {file_path}...")
    try:
        df = pd.read_csv(file_path)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values(by=['ticker', 'date'])
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def calculate_indicators(df):
    df['SMA_10'] = df['close'].rolling(window=10).mean()
    df['SMA_20'] = df['close'].rolling(window=20).mean()
    
    df['EMA_10'] = df['close'].ewm(span=10, adjust=False).mean()
    df['EMA_20'] = df['close'].ewm(span=20, adjust=False).mean()
    
    return df

def process_ticker(ticker_df, ticker):
    ticker_df = ticker_df.set_index('date')
    
    monthly_df = ticker_df.resample('M').agg({
        'open': 'first',
        'high': 'max',
        'low': 'min',
        'close': 'last',
        'volume': 'sum'
    })
    
    monthly_df = calculate_indicators(monthly_df)
    
    output_columns = ['open', 'high', 'low', 'close', 'SMA_10', 'SMA_20', 'EMA_10', 'EMA_20']
    monthly_df = monthly_df[output_columns]
    
    monthly_df = monthly_df.round(4)
    
    return monthly_df

def main():
    input_file = 'dataset_repo/output_file.csv'
    output_dir = 'output_files'
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    df = load_data(input_file)
    if df is None:
        return

    tickers = df['ticker'].unique()
    print(f"Found {len(tickers)} tickers: {tickers}")
    
    for ticker in tickers:
        print(f"Processing {ticker}...")
        ticker_df = df[df['ticker'] == ticker].copy()
        
        if ticker_df.empty:
            print(f"No data for {ticker}, skipping.")
            continue
            
        processed_df = process_ticker(ticker_df, ticker)
        
        row_count = len(processed_df)
        if row_count != 24:
            print(f"WARNING: {ticker} has {row_count} rows, expected 24.")
        
        output_file = os.path.join(output_dir, f"result_{ticker}.csv")
        processed_df.to_csv(output_file)
        print(f"Saved {output_file}")

if __name__ == "__main__":
    main()
