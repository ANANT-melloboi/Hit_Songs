# Music Recommendation System

A Streamlit web application that recommends songs based on their audio features similarity.

## Features

- Data exploration dashboard
- Content-based music recommendations
- Similarity-based song discovery
- Interactive visualizations

## Installation

1. Clone this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit app:
```
streamlit run app.py
```

## Application Modes

1. **Introduction**: Learn about the app and its features
2. **Data Preparation**: Prepare your Spotify datasets for recommendations
3. **Data Exploration**: Upload and explore your dataset
4. **Recommendations**: Get personalized music recommendations based on your preferences

## How It Works

The recommendation system uses content-based filtering to suggest songs that are similar to your preferences:

1. **Based on a seed song**: Select a song you like, and the system finds similar songs based on audio features
2. **Based on custom preferences**: Set your preferred values for different audio features to discover matching songs

## Data Format

For best results, your CSV file should contain these columns:
- `track_name`: Name of the song
- `artist_name`: Name of the artist
- Audio features:
  - `danceability`: Danceability score (0.0 to 1.0)
  - `energy`: Energy level (0.0 to 1.0)
  - `tempo`: Tempo in beats per minute
  - `valence`: Musical positiveness (0.0 to 1.0)
  - And more...

## Working with Spotify Datasets

This app works particularly well with Spotify Audio Features datasets. Simply place your Spotify CSV files in the project folder and run the preprocessing script:

```
python preprocess_spotify_data.py
```

## Requirements

- Python 3.7+
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn