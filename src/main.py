"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from src.recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 
    print("Loaded songs:", len(songs))
    # Starter example profile
    user_prefs = {"genre": "pop", "mood": "happy", "energy": 0.8}

    recommendations = recommend_songs(user_prefs, songs, k=5)

    profile_str = ", ".join(f"{key}={value}" for key, value in user_prefs.items())
    print(f"\nUser profile: {profile_str}")

    print("\n" + "=" * 44)
    print("  TOP RECOMMENDATIONS")
    print("=" * 44)

    for rank, rec in enumerate(recommendations, start=1):
        # Each item is (song, score, explanation), where explanation
        # is a comma-separated string of the reasons the scorer produced.
        song, score, explanation = rec
        reasons = explanation.split(", ") if explanation else []

        print(f"\n{rank}. {song['title']}  —  {song['artist']}")
        print(f"   Score: {score:.2f}")
        print("   Reasons:")
        if reasons:
            for reason in reasons:
                print(f"     • {reason}")
        else:
            print("     • (no matching criteria)")

    print("\n" + "=" * 44)


if __name__ == "__main__":
    main()
