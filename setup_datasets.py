import shutil
import os
import glob

def copy_spotify_datasets():
    """
    Helper script to copy Spotify datasets from the user's Downloads folder to the project folder.
    """
    # Common locations where the datasets might be
    possible_paths = [
        r"C:\Users\mell3oboi\Downloads\archive (5)\SpotifyAudioFeaturesNov2018.csv",
        r"C:\Users\mell3oboi\Downloads\archive (5)\SpotifyAudioFeaturesApril2019.csv",
        r"C:\Users\mell3oboi\Downloads\SpotifyAudioFeaturesNov2018.csv",
        r"C:\Users\mell3oboi\Downloads\SpotifyAudioFeaturesApril2019.csv"
    ]
    
    copied_files = []
    
    print("Looking for Spotify datasets...")
    
    for source_path in possible_paths:
        if os.path.exists(source_path):
            filename = os.path.basename(source_path)
            destination_path = os.path.join(os.getcwd(), filename)
            
            try:
                shutil.copy2(source_path, destination_path)
                print(f"✓ Copied {filename} to project folder")
                copied_files.append(filename)
            except Exception as e:
                print(f"✗ Failed to copy {filename}: {e}")
        else:
            print(f"- {os.path.basename(source_path)} not found at {source_path}")
    
    if copied_files:
        print(f"\nSuccessfully copied {len(copied_files)} files:")
        for file in copied_files:
            print(f"  - {file}")
        print("\nYou can now run the preprocessing script:")
        print("  python preprocess_spotify_data.py")
    else:
        print("\nNo datasets were found. Please make sure the files exist in your Downloads folder.")
        print("Alternatively, you can manually copy the files to this folder.")

if __name__ == "__main__":
    copy_spotify_datasets()