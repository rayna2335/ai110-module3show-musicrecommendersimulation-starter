# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

You can include a simple diagram or bullet list if helpful.

The system works by simply calcualting all the points from each category of songs and order them in chronological order. The songs with the most points (on top of the lists) are are a good match for the users preferences. When we talk about "Songs" used in the system, the features include, genre, mood, speed(bpm), energy. The UserProfile would store users prefered music characteristics such as, favorite genre, pefered mood, preferred energy level, and prefered BPM. As for the Recommender computes a score for each songs by comparing its features to the users preferences. For instance, if genre matchs users favorite genre, the song earns points. If the mood matches, it earns additional points. And for energy and temp, the recommender checks how close the songs value are to the useres prefered values. Songs with values closer to the uisers preferences recieve higher scores, while songs that are farther away recieve fewer points.

Finalized algorithm recipe:
  - Each song starts at 0

  Scoring rules:
    - +2 points if the genre matches
    - 1.0 points if the mo of matches users prefered song
    and add energy points by taking the songs energy and subtracting that by the targets energy/oii. the score thats closer to the users prefered energy recieves higher scores. 

Bias
- this recommender give the most points to genre and this allows a song whith the correct genre might rank higher with better mood and energy. Since the takeing only 3 factors. The recommender will not show the most accurate results.                                                                                                                                                                                                                                                                                                                                             
---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```
Loading songs from data/songs.csv...
Loaded songs: 18

User profile: genre=pop, mood=happy, energy=0.8

============================================
  TOP RECOMMENDATIONS
============================================

1. Sunrise City  —  Neon Echo
   Score: 3.98
   Reasons:
     • Genre match (+2.0)
     • Mood match (+1.0)
     • Energy similarity (+0.98)

2. Gym Hero  —  Max Pulse
   Score: 2.87
   Reasons:
     • Genre match (+2.0)
     • Energy similarity (+0.87)

3. Rooftop Lights  —  Indigo Parade
   Score: 1.96
   Reasons:
     • Mood match (+1.0)
     • Energy similarity (+0.96)

4. Concrete Dreams  —  MC Cascade
   Score: 1.00
   Reasons:
     • Energy similarity (+1.00)

5. Golden Hour Groove  —  Funk Committee
   Score: 0.98
   Reasons:
     • Energy similarity (+0.98)

============================================
```


```
phase 4 step 1:

===== High-Energy Pop =====
Sunrise City (3.92)
Reasons: Genre match (+2.0), Mood match (+1.0), Energy similarity (+0.92)
Gym Hero (2.97)
Reasons: Genre match (+2.0), Energy similarity (+0.97)
Rooftop Lights (1.86)
Reasons: Mood match (+1.0), Energy similarity (+0.86)
Storm Runner (0.99)
Reasons: Energy similarity (+0.99)
Pulse Reactor (0.95)
Reasons: Energy similarity (+0.95)

===== Chill Lofi =====
Library Rain (3.95)
Reasons: Genre match (+2.0), Mood match (+1.0), Energy similarity (+0.95)
Midnight Coding (3.88)
Reasons: Genre match (+2.0), Mood match (+1.0), Energy similarity (+0.88)
Focus Flow (2.90)
Reasons: Genre match (+2.0), Energy similarity (+0.90)
Spacewalk Thoughts (1.98)
Reasons: Mood match (+1.0), Energy similarity (+0.98)
Moonlit Sonata Drift (0.94)
Reasons: Energy similarity (+0.94)

===== Deep Intense Rock =====
Storm Runner (3.96)
Reasons: Genre match (+2.0), Mood match (+1.0), Energy similarity (+0.96)
Gym Hero (1.98)
Reasons: Mood match (+1.0), Energy similarity (+0.98)
Pulse Reactor (1.00)
Reasons: Energy similarity (+1.00)
Iron Verdict (0.98)
Reasons: Energy similarity (+0.98)
Sunrise City (0.87)
Reasons: Energy similarity (+0.87)
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

- One weakness I discovered during this experient is that it only considered genre,mood, and energy scoring features in this app. It disregards like the tempo, acusticness and artist types are ignored even thorugh they need to be taken into account to the type of musics playing. This can cause the same songs to be recommended repeatedly and reduce the diversity of recommendation of songs. Additionally, if one genre has more sonfs then the other, the user wil most lilkely recieve recommendtion in the genre creating a "filter bubble".

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



