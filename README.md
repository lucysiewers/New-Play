# Next Play

My app helps a game developer decide which game to make next by which genre is most highly rated, which genre has few games but lots of players, and which genre has the most players that play for a long time.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Problem
Game developers face the difficult decision of determining what type of game to develop next. Before investing time, money, and resources into developing a new game, developers need to understand customer satisfaction, market competition, and player engagement across different genres.  

With so much data available, it can be difficult for developers to identify which genres present the best opportunities. Next Play analyzes this data and provides a recommendation to help developers make a more informed business decision. 


## What it does
My app answers three questions:
1. ** Which genres have the best rated games? **
   The app calculates the average positive review percentage for each genre and displays the top 10 highest-rated genres. 
3. **Which genres have many players but few games?**
   The app identifies genres with fewer than 200 games in the dataset and ranks them by their average estimated number of owners per game. This helps identify potential opportunities with relatively low competition. 
5. **Which games have the most players that play for a long time?**
   The app calculates average playtime, average estimated ownership, and estimated  average total hours played per game for each genre. It ranks genres by estimated average total hours player per game 

After answering these three subquestions, the app uses the Google Gemini API to analyze the results and recommend a genre for the developer's next game. Gemini also provides supporting statistics, suggested game features, and potential risks and limitations. 

## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas, in Google Colab
- Google Gemini API

## How to run it
1. Download `steam_games.csv` from this repository.
2. Upload the CSV file to a folder in your Google Drive.
3. Open `New_Play.ipynb` in Google Colab.
4. Obtain a Gemini API key from
   [Google AI Studio](https://aistudio.google.com/apikey).
5. Open the Secrets tab in Google Colab.
6. Create a secret named `GOOGLE_API_KEY` and enter your
   Gemini API key as its value.
7. Enable notebook access for the secret.
8. Select Runtime > Run all.
9. Authorize Google Drive access when prompted.
10. View the results of the three subquestions and the
    final Gemini-generated recommendation at the bottom
    of the notebook.


## Example output

### Subquestion 1: Highest-Rated Genres

| Genre | Average Positive Rating | Number of Games |
|---|---:|---:|
| Indie | 89.65% | 429 |
| Casual | 88.63% | 146 |
| Simulation | 86.73% | 256 |
| Adventure | 86.17% | 425 |
| Strategy | 85.07% | 205 |

### Subquestion 2: Underserved Genres

| Genre | Number of Games | Average Owners (Millions) |
|---|---:|---:|
| Free To Play | 189 | 5.07 |
| Massively Multiplayer | 108 | 4.58 |
| Early Access | 69 | 2.83 |
| Sports | 39 | 2.72 |
| Casual | 146 | 2.39 |
| Racing | 31 | 1.93 |

### Subquestion 3: Player Engagement

| Genre | Average Playtime (Hours) | Estimated Average Total Hours per Game (Millions) |
|---|---:|---:|
| Free To Play | 23.43 | 1227.61 |
| Strategy | 36.35 | 810.28 |
| Action | 26.71 | 512.75 |
| Massively Multiplayer | 44.82 | 381.27 |
| RPG | 32.41 | 222.87 |

### Final Recommendation

Based on the results of the three subquestions, Gemini
recommended developing a **Strategy game**.

Strategy games have:

- An average positive review rating of 85.07%.
- 205 games represented in the dataset.
- An average of 3.01 million estimated owners per game.
- An average playtime of 36.35 hours.
- An estimated average total of 810.28 million hours
  played per game.

Although Strategy does not qualify as an underserved genre
under the threshold of fewer than 200 games, it offers a
balance of customer satisfaction, market competition,
estimated ownership, and player engagement.

Gemini's recommendation may vary between runs and should
be reviewed for accuracy.
## AI Use Disclosure

**Tools used:** ChatGPT and Google Gemini.

**What I asked AI:** I used ChatGPT to help develop my
Python code, troubleshoot errors, and give me suggestions for lines of code if I was stuck or needed to do something that I hadn't learned yet. I used Google Gemini in colab to help debug my lines of code or to explain errors if what I wrote wasn't working. 

**What I changed:** I revised the suggested code to fit my
dataset and business questions, improved the formatting of
my outputs, removed unnecessary code, and refined the Gemini
prompt to improve the accuracy of its recommendations.

**What I wrote myself:** I wrote a lot of the small lines of code within my work. I used the knowledge that I had and wrote the code to the best of my ability and used Chat GPT to edit it and make it work better to my needs. 

**My understanding:** I understand that different functions and classes can be used for the same data set. I know have a better understanding of how code builds on each other and that one line can be used in many different ways.  
## Author
Lucy Siewers

University of Georgia 
