import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error
from math import sqrt

# Set page configuration
st.set_page_config(
    page_title="Music Recommendation System",
    page_icon="🎵",
    layout="wide"
)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'intro'

# Function to create sample song dataset
@st.cache_data
def create_sample_dataset():
    np.random.seed(42)
    n_songs = 1000
    
    # Generate sample song data
    sample_data = {
        'track_name': [f'Song {i}' for i in range(1, n_songs+1)],
        'artist_name': [f'Artist {chr(65 + i%26)}' for i in range(n_songs)],
        'danceability': np.random.beta(2, 2, n_songs),
        'energy': np.random.beta(2, 2, n_songs),
        'valence': np.random.beta(2, 2, n_songs),
        'acousticness': np.random.beta(2, 2, n_songs),
        'tempo': np.random.uniform(80, 180, n_songs)
    }
    
    return pd.DataFrame(sample_data)

# Function to find matching songs
def find_matching_songs(df, preferences, n_recommendations=10):
    # Create user preference vector
    preference_vector = np.array([
        preferences['danceability'],
        preferences['energy'],
        preferences['valence'],
        preferences['acousticness'],
        preferences['tempo']
    ])
    
    # Get feature data from dataset
    feature_columns = ['danceability', 'energy', 'valence', 'acousticness', 'tempo']
    feature_data = df[feature_columns].values
    
    # Normalize tempo for similarity calculation
    feature_data_normalized = feature_data.copy()
    feature_data_normalized[:, -1] = feature_data_normalized[:, -1] / 200  # Normalize tempo
    
    preference_vector_normalized = preference_vector.copy()
    preference_vector_normalized[-1] = preference_vector_normalized[-1] / 200  # Normalize tempo
    
    # Calculate cosine similarities
    similarities = cosine_similarity([preference_vector_normalized], feature_data_normalized)[0]
    
    # Create a dataframe with similarities
    df_copy = df.copy()
    df_copy['similarity'] = similarities
    
    # Sort by similarity and get top recommendations
    recommendations = df_copy.sort_values('similarity', ascending=False).head(n_recommendations)
    
    return recommendations, similarities

# Function to calculate recommendation accuracy
def calculate_accuracy(recommendations, preferences):
    # Calculate how close the recommendations are to user preferences
    feature_columns = ['danceability', 'energy', 'valence', 'acousticness', 'tempo']
    
    # Get average feature values of recommended songs
    avg_features = recommendations[feature_columns].mean().values
    
    # Get user preferences
    user_preferences = np.array([
        preferences['danceability'],
        preferences['energy'],
        preferences['valence'],
        preferences['acousticness'],
        preferences['tempo']
    ])
    
    # Normalize tempo for comparison
    avg_features_normalized = avg_features.copy()
    avg_features_normalized[-1] = avg_features_normalized[-1] / 200
    user_preferences_normalized = user_preferences.copy()
    user_preferences_normalized[-1] = user_preferences_normalized[-1] / 200
    
    # Calculate RMSE between user preferences and average of recommendations
    rmse = sqrt(mean_squared_error(user_preferences_normalized, avg_features_normalized))
    
    # Calculate accuracy as 1 - RMSE (higher is better, max 1.0)
    accuracy = max(0, 1 - rmse)
    
    return accuracy

# Page content
if st.session_state.page == 'intro':
    # Title and description
    st.title("🎵 Music Recommendation System")
    st.markdown("""
    This application recommends songs that match your musical preferences.
    """)
    
    st.subheader("How It Works")
    st.markdown("""
    1. Our system analyzes thousands of songs based on their audio features
    2. You set your preferences for different musical characteristics
    3. We find songs that closely match your preferences using advanced algorithms
    """)
    
    st.subheader("Key Audio Features")
    st.markdown("""
    - **Danceability**: How suitable a track is for dancing
    - **Energy**: Perceptual measure of intensity and activity
    - **Valence**: Musical positiveness conveyed by a track
    - **Acousticness**: Confidence measure of whether the track is acoustic
    - **Tempo**: Overall estimated tempo in beats per minute
    """)
    
    st.subheader("Personalized Recommendations")
    st.markdown("""
    Unlike simple hit prediction, our system finds actual songs that match your taste,
    helping you discover new music you'll love.
    """)
    
    # Better aligned buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Find Matching Songs", use_container_width=True):
            st.session_state.page = 'preferences'
            st.rerun()

elif st.session_state.page == 'preferences':
    # Title
    st.title("🎵 Music Recommendation System")
    
    st.subheader("Enter Your Musical Preferences")
    st.markdown("Adjust the sliders to match your preferred audio features and discover songs you'll love.")
    
    # Create sliders for audio features
    danceability = st.slider("Danceability (How suitable for dancing)", 0.0, 1.0, 0.5, 0.01)
    energy = st.slider("Energy (Intensity and activity)", 0.0, 1.0, 0.5, 0.01)
    valence = st.slider("Valence (Musical positiveness)", 0.0, 1.0, 0.5, 0.01)
    acousticness = st.slider("Acousticness (Confidence it's acoustic)", 0.0, 1.0, 0.5, 0.01)
    tempo = st.slider("Tempo (Beats per minute)", 50.0, 200.0, 120.0, 1.0)
    
    # Create preferences dictionary
    preferences = {
        'danceability': danceability,
        'energy': energy,
        'valence': valence,
        'acousticness': acousticness,
        'tempo': tempo
    }
    
    # Better aligned buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Show Me Matching Songs", use_container_width=True):
            # Create sample dataset
            df = create_sample_dataset()
            
            # Find matching songs
            recommendations, similarities = find_matching_songs(df, preferences)
            
            # Calculate accuracy
            accuracy = calculate_accuracy(recommendations, preferences)
            
            # Display results header
            st.header("🎶 Songs That Match Your Preferences")
            
            # Display accuracy
            st.subheader("🎯 Recommendation Accuracy")
            st.markdown(f"System Accuracy: **{accuracy:.1%}**")
            st.markdown("*Accuracy measures how closely the recommended songs match your preferences*")
            
            # Display the matching songs in a prominent way
            for i, (_, song) in enumerate(recommendations.iterrows()):
                # Create columns for better layout
                col1, col2, col3 = st.columns([3, 2, 1])
                
                with col1:
                    st.markdown(f"**{song['track_name']}** by *{song['artist_name']}*")
                
                with col2:
                    # Display key features as badges
                    st.markdown(f"🎧 Dance: {song['danceability']:.2f} | ⚡ Energy: {song['energy']:.2f} | 😊 Mood: {song['valence']:.2f}")
                
                with col3:
                    # Display similarity score as a progress bar
                    st.progress(float(song['similarity']))
                    st.caption(f"Match: {song['similarity']:.1%}")
                
                # Add a separator except for the last item
                if i < len(recommendations) - 1:
                    st.markdown("---")
            
            # Add a summary section
            st.subheader("📊 Summary")
            st.markdown(f"Found **{len(recommendations)}** songs that match your preferences:")
            st.markdown(f"- Best match: **{recommendations.iloc[0]['track_name']}** by *{recommendations.iloc[0]['artist_name']}* ({recommendations.iloc[0]['similarity']:.1%} match)")
            st.markdown(f"- Worst match in list: **{recommendations.iloc[-1]['track_name']}** by *{recommendations.iloc[-1]['artist_name']}* ({recommendations.iloc[-1]['similarity']:.1%} match)")
            
            # Show feature comparison for top match
            st.subheader("🎯 Detailed Comparison (Top Match)")
            top_song = recommendations.iloc[0]
            
            # Create comparison table with proper data types
            comparison_data = {
                'Feature': ['Danceability', 'Energy', 'Valence', 'Acousticness', 'Tempo'],
                'Your Preference': [
                    f"{preferences['danceability']:.3f}",
                    f"{preferences['energy']:.3f}",
                    f"{preferences['valence']:.3f}",
                    f"{preferences['acousticness']:.3f}",
                    f"{preferences['tempo']:.1f}"
                ],
                'Top Song': [
                    f"{top_song['danceability']:.3f}",
                    f"{top_song['energy']:.3f}",
                    f"{top_song['valence']:.3f}",
                    f"{top_song['acousticness']:.3f}",
                    f"{top_song['tempo']:.1f}"
                ]
            }
            
            comparison_df = pd.DataFrame(comparison_data)
            st.table(comparison_df)
    
    # Back button with better alignment
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Back to Introduction", use_container_width=True):
            st.session_state.page = 'intro'
            st.rerun()
