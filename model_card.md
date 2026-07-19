# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

MusicTune 1.0
---

## 2. Intended Use  

Describe what your recommender is designed to do and who it is for. 

Prompts:  

- What kind of recommendations does it generate  
- What assumptions does it make about the user  
- Is this for real users or classroom exploration  

MusicTune 1.0 is designed to suggest you songs based on your preferences such as genre, mood, and desired energy of the song. This is based on a classroom to demonstrate how recommendation systems work but it is desgined in a realistic user preferences.

---

## 3. How the Model Works  

Explain your scoring approach in simple language.  

Prompts:  

- What features of each song are used (genre, energy, mood, etc.)  
- What user preferences are considered  
- How does the model turn those into a score  
- What changes did you make from the starter logic  

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

MusicTune 1.0 compares each songs in datasets and recommend the most likeable songs to the user. The app looks at the users song preferences such as energy level, genre, mood, etc.. The songs that matches the closest level returns a highest score and will appear in the highest recommended list. In the recommender.py I changed the energy level for each of the genre and this showed that changing weighrs can significatnly affects the scores of recommended musics.
---

## 4. Data  

Describe the dataset the model uses.  

Prompts:  

- How many songs are in the catalog  
- What genres or moods are represented  
- Did you add or remove data  
- Are there parts of musical taste missing in the dataset  


In the song catalog there are 18 total songs. The datasets include songs with song title, artist, genre, mood, energy,tempo_bpm, valence, danceability, acousticness. The song list includes variety of genres and mood including pop, rock and lofi. I did not remove any songs from the dataasets. While the datasets includes many diferent song types, the current recommender only use genre, mood, and energy to depict the type of songs that the user wants.

---

## 5. Strengths  

Where does your system seem to work well  

Prompts:  

- User types for which it gives reasonable results  
- Any patterns you think your scoring captures correctly  
- Cases where the recommendations matched your intuition  

The MusicTune 1.0 recommends songs that match the users requested style ond energy, making the result more reasonable. Patterns that I notice when I know that the scoring captures correctly is when I change the weight of each song. Changing the weight of each song chnages the frquency of recommended songs and the results I get are expected.
---

## 6. Limitations and Bias 

Where the system struggles or behaves unfairly. 

Prompts:  

- Features it does not consider  
- Genres or moods that are underrepresented  
- Cases where the system overfits to one preference  
- Ways the scoring might unintentionally favor some users  

Some of the limitations of the MusicTune 1.0 is that it only considers genre, mood and energy when scoring the songs features like tempo, daceability and accustics. Some scoring behavior can unintentionaly favor other which come to disadvantage. This occurs when there is more songs from the same artist or genre then others, so having variety of songs from different types can make recommendations more fair. 
---

## 7. Evaluation  

How you checked whether the recommender behaved as expected. 

Prompts:  

- Which user profiles you tested  
- What you looked for in the recommendations  
- What surprised you  
- Any simple tests or comparisons you ran  

No need for numeric metrics unless you created some.

- I tested three differnt user profiles using high energy pop, chill lofi, and deep intense rock. Increasing the weight on energy level moved the songs to differnt genre even when it should belong in differnt genre. This small changes can drastically change the scoring weight and affecting the recommendation results.
---

## 8. Future Work  

Ideas for how you would improve the model next.  

Prompts:  

- Additional features or preferences  
- Better ways to explain recommendations  
- Improving diversity among the top results  
- Handling more complex user tastes  

If I continued develping this app, I would include additional features such as being able to configure tempo, and genre when calculating the scores. Training the data to bring up the most relevant songs by learning from user feedback. Overtime learning from the users favorite data results to be more personalized.
---

## 9. Personal Reflection  

A few sentences about your experience.  

Prompts:  

- What you learned about recommender systems  
- Something unexpected or interesting you discovered  
- How this changed the way you think about music recommendation apps  

This project helped me understnad and learn how recommendation system logic works. And using the scoreing rules make it more accurate to give uses what the user wants. I learned that even small changes to song weights can show a more personalized songs. Overall this project helped me understnad how recommended songs work such as in Spotify and Apple. They calculate the weight scores to give the most accurate and close genres of the music that the user likes.