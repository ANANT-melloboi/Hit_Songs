import pandas as pd
import numpy as np
import glob
import os

def preprocess_spotify_data():
    """
    Preprocess Spotify datasets for music recommendation system.
    This function cleans and prepares the data for content-based recommendations.
    """
    print("Looking for Spotify datasets...")
    
    # Look for CSV files in the current directory
    csv_files = glob.glob("*.csv")
    
    if not csv_files:
        print("No CSV files found in current directory.")
        print("Please place your Spotify datasets in this folder.")
        return None
    
    all_data = []
    
    for csv_file in csv_files:
        print(f"Processing {csv_file}...")
        try:
            df = pd.read_csv(csv_file)
            print(f"  - Loaded {len(df)} rows")
            all_data.append(df)
        except Exception as e:
            print(f"  - Error reading {csv_file}: {e}")
    
    if not all_data:
        print("No data loaded.")
        return None
    
    # Combine all datasets
    combined_df = pd.concat(all_data, ignore_index=True)
    print(f"Combined dataset has {len(combined_df)} rows")
    
    # Remove duplicates based on track_id if it exists
    if 'track_id' in combined_df.columns:
        initial_rows = len(combined_df)
        combined_df = combined_df.drop_duplicates(subset=['track_id'])
        print(f"Removed {initial_rows - len(combined_df)} duplicate tracks")
    
    # Select relevant audio features
    audio_features = [
        'danceability', 'energy', 'key', 'loudness', 'mode', 
        'speechiness', 'acousticness', 'instrumentalness', 
        'liveness', 'valence', 'tempo', 'duration_ms'
    ]
    
    # Filter to only include available features
    available_features = [col for col in audio_features if col in combined_df.columns]
    print(f"Available audio features: {available_features}")
    
    # Select final columns for the recommendation system
    # Include track information if available
    track_info_cols = ['track_id', 'track_name', 'artist_name', 'album_name']
    available_track_info = [col for col in track_info_cols if col in combined_df.columns]
    
    final_columns = available_track_info + available_features
    processed_df = combined_df[final_columns].copy()
    
    # Handle missing values
    for col in available_features:
        if processed_df[col].isnull().sum() > 0:
            processed_df[col] = processed_df[col].fillna(processed_df[col].mean())
    
    # Remove rows with missing track information if track info is important
    if 'track_name' in processed_df.columns and 'artist_name' in processed_df.columns:
        initial_rows = len(processed_df)
        processed_df = processed_df.dropna(subset=['track_name', 'artist_name'])
        print(f"Removed {initial_rows - len(processed_df)} rows with missing track information")
    
    # Save processed dataset
    output_filename = "processed_spotify_data.csv"
    processed_df.to_csv(output_filename, index=False)
    print(f"Processed dataset saved as '{output_filename}'")
    print(f"Dataset shape: {processed_df.shape}")
    
    return processed_df

def analyze_processed_data(df):
    """
    Analyze the processed dataset
    """
    if df is None:
        return
    
    print("\n--- Dataset Analysis ---")
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Show some sample data
    print("\nSample data:")
    print(df.head())
    
    # Show feature statistics
    audio_features = [
        'danceability', 'energy', 'key', 'loudness', 'mode', 
        'speechiness', 'acousticness', 'instrumentalness', 
        'liveness', 'valence', 'tempo', 'duration_ms'
    ]
    
    available_features = [col for col in audio_features if col in df.columns]
    if available_features:
        print("\nFeature statistics:")
        print(df[available_features].describe())

if __name__ == "__main__":
    processed_data = preprocess_spotify_data()
    analyze_processed_data(processed_data)