import pandas as pd
import glob
import os

def check_spotify_datasets():
    """
    Utility function to check the structure of Spotify datasets
    """
    print("Checking Spotify datasets...")
    
    # Look for CSV files in the current directory
    csv_files = glob.glob("*.csv")
    
    if not csv_files:
        print("No CSV files found in current directory.")
        print("Please place your Spotify datasets in this folder.")
        return
    
    for csv_file in csv_files:
        print(f"\n--- Analyzing {csv_file} ---")
        try:
            df = pd.read_csv(csv_file)
            print(f"Shape: {df.shape}")
            print(f"Columns: {list(df.columns)}")
            print("\nFirst few rows:")
            print(df.head())
            print("\nData types:")
            print(df.dtypes)
            print("\nMissing values:")
            print(df.isnull().sum())
        except Exception as e:
            print(f"Error reading {csv_file}: {e}")

if __name__ == "__main__":
    check_spotify_datasets()