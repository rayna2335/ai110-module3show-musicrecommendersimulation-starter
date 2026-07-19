"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 
    print("Loaded songs:", len(songs))
    # Starter example profile
    profiles = [
        {
            "name": "High-Energy Pop",
            "genre": "pop",
            "mood": "happy",
            "energy": 0.7
        },
        {
            "name": "Chill Lofi",
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.3
        },
        {
            "name": "Deep Intense Rock",
            "genre": "rock",
            "mood": "intense",
            "energy": 0.95
        }
    ]
    
    for profile in profiles:
        print(f"\n===== {profile['name']} =====")

        recommendations = recommend_songs(profile, songs, k=5)

        for song, score, explanation in recommendations:
            print(f"{song['title']} ({score:.2f})")
            print(f"Reasons: {explanation}")


if __name__ == "__main__":
    main()
