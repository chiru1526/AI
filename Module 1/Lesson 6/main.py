import time, pandas as pd
from textblob import TextBlob
try:
    df=pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print("File does not exist")

genres=sorted({
    genre.strip()
    for row in df["Genre"].dropna().str.split(", ")
    for genre in row
})
def dots():
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()
def sentiment(polarity):
    if polarity>0:
        return "Positive"
    elif polarity<0:
        return "Negative"
    else:
        return "Neutral"
def recommend(genre=None, mood=None, rating=None, n=5):
    data=df
    if genre:
        data=data[data["Genre"].str.contains(genre, case=False,na=False)]
    if rating is not None:
        data[data["IMDB_Rating"]>=rating]
    if data.empty:
        return "No suitable movie reccomendations found."
    recommendations=[]

    for _, row in data.sample(frac=1).iterrows():
        overview=row["Overview"]
        if pd.isna(overview):
            continue
        polarity=TextBlob(overview).sentiment.polarity

        if mood:
            if polarity >= 0:
                recommendations.append((row["Series_Title"],polarity))
        else:
            recommendations.append((row["Series_Title"],polarity))
        if len(recommendations)==n:
            break
    if recommendations:
        return recommendations
    else:
        return "No suitable movie recommendations found."

def show(recommendations):
    print("\nMovie Recommendations:\n")

    for i, (title, polarity)in enumerate(recommendations, start=1):
        print(f"{i}. {title}")
        print(f"  Sentiment: {sentiment(polarity)}")
        print(f"  Polarity: {polarity:.2f}\n")

def get_genre():
    print("\nAvailable Genres:\n")
    for i, genre in enumerate(genres, start=1):
        print(f"{i}. {genre}")

    while True:
        choice=input("\nEnter genre number or name: ").strip()
        if choice.isdigit():
            index=int(choice)
            if 1<= index <= len(genres):
                return genres[index-1]

        if choice.title() in genres:
            return choice.title()
        print("Invalid input. Try again.")

    
