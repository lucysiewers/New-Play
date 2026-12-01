import streamlit as st
import pandas as pd
from google import genai
from pathlib import Path

# Set up the website
st.set_page_config(
    page_title="Next Play",
    page_icon="🎮",
    layout="wide"
)

# Load the dataset from the GitHub repository
games = pd.read_csv(
    Path(__file__).parent / "steam_games.csv"
)

# Subquestion 1: Find the highest-rated genres
def highest_rated_genres(games):
    games = games.dropna(subset=["genres"]).copy()

    games["genres"] = games["genres"].str.split(",")
    games = games.explode("genres")
    games["genres"] = games["genres"].str.strip()

    genre_ratings = games.groupby("genres")["pct_pos_total"].agg(
        ["mean", "count"]
    )

    genre_ratings = genre_ratings.sort_values(
        "mean", ascending=False
    )

    return genre_ratings.head(10).round(2)


# Subquestion 2: Find underserved genres
def find_underserved_genres(games):
    games_2 = games.copy()

    games_2["genres"] = games_2["genres"].str.split(",")
    games_2 = games_2.explode("genres")
    games_2["genres"] = games_2["genres"].str.strip()

    genre_demand = games_2.groupby("genres").agg(
        number_of_games=("appid", "nunique"),
        total_owners=("owners_low", "sum"),
        average_owners=("owners_low", "mean")
    )

    low_competition = genre_demand[
        genre_demand["number_of_games"] < 200
    ].copy()

    low_competition = low_competition.sort_values(
        "average_owners", ascending=False
    )

    low_competition["total_owners"] = (
        low_competition["total_owners"] / 1000000
    )

    low_competition["average_owners"] = (
        low_competition["average_owners"] / 1000000
    )

    low_competition = low_competition.rename(columns={
        "total_owners": "total_owners_millions",
        "average_owners": "average_owners_millions"
    })

    return low_competition.round(2)


# Subquestion 3: Find genres with high player engagement
def find_engaging_genres(games):
    games_3 = games.copy()

    games_3 = games_3.dropna(
        subset=["genres", "avg_playtime_hours", "owners_low"]
    )

    games_3["genres"] = games_3["genres"].str.split(",")
    games_3 = games_3.explode("genres")
    games_3["genres"] = games_3["genres"].str.strip()

    games_3["total_hours"] = (
        games_3["owners_low"] *
        games_3["avg_playtime_hours"]
    )

    genre_engagement = games_3.groupby("genres").agg(
        number_of_games=("appid", "nunique"),
        average_playtime=("avg_playtime_hours", "mean"),
        average_owners=("owners_low", "mean"),
        average_total_hours=("total_hours", "mean")
    )

    genre_engagement = genre_engagement.sort_values(
        "average_total_hours", ascending=False
    )

    genre_engagement["average_owners"] = (
        genre_engagement["average_owners"] / 1000000
    )

    genre_engagement["average_total_hours"] = (
        genre_engagement["average_total_hours"] / 1000000
    )

    genre_engagement = genre_engagement.rename(columns={
        "average_owners": "average_owners_millions",
        "average_total_hours": "average_total_hours_millions"
    })

    return genre_engagement.head(10).round(2)


# Create the Next Play class
class NextPlay:
    def __init__(self, games):
        self.games = games

    def ratings(self):
        return highest_rated_genres(self.games)

    def demand(self):
        return find_underserved_genres(self.games)

    def engagement(self):
        return find_engaging_genres(self.games)

    def recommendation(self):
        return generate_recommendation(self)


# Generate a recommendation using Gemini
def generate_recommendation(app):

    key = st.secrets["GOOGLE_API_KEY"]
    client = genai.Client(api_key=key)

    MODEL = "gemini-flash-lite-latest"

    ratings = app.ratings()
    demand = app.demand()
    engagement = app.engagement()

    prompt = f"""
    You are a business advisor helping a video game
    developer decide what type of game to create next.

    Analyze the following results from a dataset of
    {len(app.games)} Steam games.

    Highest-rated genres:
    {ratings.to_string()}

    Genres with fewer games and high ownership:
    {demand.to_string()}

    Genres with high player engagement:
    {engagement.to_string()}

    Based on these results:

    1. Recommend one game genre to develop next.
    2. Explain the recommendation using customer
       satisfaction, market competition, estimated
       ownership, and player engagement.
    3. Support the recommendation with specific statistics.
    4. Suggest features that the developer should consider.
    5. Explain potential risks and limitations.

    Important instructions:

    - Free To Play is a pricing model, and Early Access
      is a release status rather than a traditional genre.
    - Only report statistics provided in the tables.
    - Do not invent or calculate additional statistics.
    - Columns ending in _millions are measured in millions.
    - Always include the word million when reporting
      values from these columns.
    - average_total_hours_millions is estimated average
      total hours played per game, measured in millions.
    - average_owners_millions is estimated average
      ownership per game, measured in millions.
    - average_playtime is measured in hours.
    - The mean rating is the average percentage
      of positive reviews.
    - Underserved genres have strictly fewer than 200 games.
    - Genres with 200 or more games may be recommended
      but do not qualify as underserved.
    - Ownership does not necessarily represent active
      players or paying customers.
    - Do not interpret fewer games as proof of unmet demand.
    - Do not imply that correlations prove causation.
    - The dataset contains the 1,000 most-reviewed Steam
      games and is not a random sample of the marketplace.
    - Distinguish data findings from business suggestions.
    - Check that every statistic matches the tables.
    - Keep the recommendation professional and concise.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# Create a Next Play object
app = NextPlay(games)

# Website title and introduction
st.title("🎮 Next Play")

st.subheader("What game should you develop next?")

st.write(
    "My app helps a game developer decide which game to "
    "make by which genre is most highly rated, which genre "
    "has few games but lots of players, and which genre "
    "has the most players that play for a long time."
)

st.metric("Steam Games Analyzed", len(games))

st.divider()

# Display Subquestion 1
st.header("1. Highest-Rated Genres")

st.write(
    "Which genres have the best-rated games?"
)

ratings = app.ratings()

st.dataframe(
    ratings.rename(columns={
        "mean": "Average Positive Rating (%)",
        "count": "Number of Rated Games"
    }),
    use_container_width=True
)

st.bar_chart(ratings["mean"], sort=False)

st.divider()

# Display Subquestion 2
st.header("2. Underserved Genres")

st.write(
    "Which genres have fewer games but high estimated "
    "ownership?"
)

st.caption(
    "Genres with fewer than 200 games are considered "
    "relatively underserved within this dataset."
)

demand = app.demand()

st.dataframe(
    demand.rename(columns={
        "number_of_games": "Number of Games",
        "total_owners_millions": "Total Owners (Millions)",
        "average_owners_millions": "Average Owners (Millions)"
    }),
    use_container_width=True
)

st.bar_chart(
    demand["average_owners_millions"],
    sort=False
)

st.divider()

# Display Subquestion 3
st.header("3. Player Engagement")

st.write(
    "Which genres have the highest player engagement?"
)

engagement = app.engagement()

st.dataframe(
    engagement.rename(columns={
        "number_of_games": "Number of Games",
        "average_playtime": "Average Playtime (Hours)",
        "average_owners_millions": "Average Owners (Millions)",
        "average_total_hours_millions":
            "Average Total Hours per Game (Millions)"
    }),
    use_container_width=True
)

st.bar_chart(
    engagement["average_total_hours_millions"],
    sort=False
)

st.divider()

# Display the AI recommendation
st.header("4. Game Development Recommendation")

st.write(
    "Generate an AI-powered recommendation based on "
    "customer satisfaction, market competition, estimated "
    "ownership, and player engagement."
)

if st.button("Generate Recommendation", type="primary"):
    with st.spinner("Analyzing results with Gemini..."):
        try:
            st.session_state["recommendation"] = app.recommendation()
        except Exception as e:
            st.error("Unable to generate a recommendation.")
            st.write("Error type:", type(e).__name__)
            st.write("Status code:", getattre(e, "code", "Unknown"))
            st.write("Error status:", getattr(e, "status", "Unknown"))
            

if "recommendation" in st.session_state:
    st.markdown(st.session_state["recommendation"])

st.caption(
    "AI-generated recommendations should be checked "
    "against the data displayed above."
)

st.divider()

# Website footer
st.caption(
    "Next Play | MIST 4600 | University of Georgia"
)

st.caption(
    "Data: The 1,000 most-reviewed Steam games. "
    "Ownership figures are estimates, and games may "
    "belong to multiple genres."
)
