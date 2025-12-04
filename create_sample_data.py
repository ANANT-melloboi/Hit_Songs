import pandas as pd
import numpy as np

# Create sample data
np.random.seed(42)
n_samples = 1000

data = {
    'danceability': np.random.uniform(0.2, 0.9, n_samples),
    'energy': np.random.uniform(0.3, 0.95, n_samples),
    'tempo': np.random.uniform(80, 180, n_samples),
    'valence': np.random.uniform(0.1, 0.9, n_samples),
    'acousticness': np.random.uniform(0, 0.9, n_samples),
    'instrumentalness': np.random.uniform(0, 0.8, n_samples),
    'liveness': np.random.uniform(0.05, 0.7, n_samples),
    'speechiness': np.random.uniform(0.03, 0.5, n_samples)
}

df = pd.DataFrame(data)

# Create a simple rule for determining hits
# Songs with higher danceability, energy, and valence are more likely to be hits
hit_probability = (
    df['danceability'] * 0.3 +
    df['energy'] * 0.3 +
    df['valence'] * 0.2 +
    df['tempo'] / 200 * 0.2
)

# Add some noise to make it more realistic
hit_probability += np.random.normal(0, 0.1, n_samples)

# Convert to binary hit indicator
df['hit'] = (hit_probability > 0.6).astype(int)

# Save to CSV
df.to_csv('sample_data.csv', index=False)
print("Sample dataset created with 1000 songs")
print(f"Number of hits: {df['hit'].sum()}")
print(f"Number of non-hits: {(1-df['hit']).sum()}")
print("\\nFirst few rows:")
print(df.head())