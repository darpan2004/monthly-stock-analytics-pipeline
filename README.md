# Monthly Stock Analytics Pipeline

This project converts daily stock price data into clean, monthly-level summaries and calculates commonly used technical indicators. The goal is to make high-frequency financial data easier to analyze at a macro level.

## Problem Overview

Given two years of daily stock price data for multiple tickers, the script:

- Resamples the data from daily to monthly frequency
- Generates accurate Open, High, Low, and Close (OHLC) values per month
- Calculates Simple Moving Averages (SMA) and Exponential Moving Averages (EMA)
- Writes the results into separate CSV files for each stock ticker

## Setup & Usage

### 1. Prerequisites
- Python 3.x
- Pandas

Install dependencies:
pip install pandas

### 2. Dataset
Place the input CSV file at:
dataset_repo/output_file.csv

### 3. Run the Script
Execute the following command:
python stock_analyzer.py

### 4. Output
The script generates 10 CSV files, one per stock ticker, named:
result_{SYMBOL}.csv

Each file contains 24 rows, representing the 24 months in the dataset.

## Assumptions & Design Choices

### Monthly Aggregation Logic
- Open: Price on the first available trading day of the month
- Close: Price on the last available trading day of the month
- High: Highest price recorded during the month
- Low: Lowest price recorded during the month
- Date: Represents the month-end (e.g., 2018-01-31)

This ensures financial accuracy, as Open and Close are not averaged but taken from specific points in time.

### Technical Indicators
All indicators are calculated only on monthly closing prices:

- SMA 10 and SMA 20:
  Simple rolling averages over 10 and 20 months

- EMA 10 and EMA 20:
  Exponential moving averages using the standard smoothing factor:
  alpha = 2 / (N + 1)

Pandas ewm(span=N, adjust=False) is used, which follows the standard recursive EMA formulation.

### Data Handling Notes
- The input CSV is expected to contain the following columns:
  date, volume, open, high, low, close, adjclose, ticker
- Data is sorted by ticker and date before processing
- Initial rows for SMA and EMA naturally contain NaN values due to window size
- Values are rounded to 4 decimal places for readability

## Project Files

- stock_analyzer.py:
  Main script containing data loading, monthly aggregation, indicator calculation, and file output logic

- result_{SYMBOL}.csv:
  Output files containing monthly analytics for each stock ticker

