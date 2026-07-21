from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

# ---------------- HOME PAGE ---------------- #

@app.route('/')
def home():
    return render_template("index.html")


# ---------------- DASHBOARD PAGE ---------------- #

@app.route('/dashboard')
def dashboard():

    # Load CSV
    df = pd.read_csv("ip project gform (Responses) - Form Responses 1.csv")

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Mood column
    mood_col = "9. How would you rate your mood most of the time?\n   (Scale 1–10)"

    # Convert mood values to numbers
    df[mood_col] = pd.to_numeric(df[mood_col], errors="coerce")

    # Dashboard calculations
    total_responses = len(df)

    average_mood = round(
        df[mood_col].dropna().mean(),
        2
    )

    most_common_friends = (
        df["How many close friends do you have?"]
        .mode()[0]
    )

    # Create Mood Graph
    mood_counts = (
        df[mood_col]
        .dropna()
        .value_counts()
        .sort_index()
    )

    plt.figure(figsize=(7, 4))
    mood_counts.plot(kind="bar", color="mediumpurple")
    plt.title("Mood Distribution")
    plt.xlabel("Mood Rating")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig("static/mood_chart.png")
    plt.close()

    return render_template(
        "dashboard.html",
        total=total_responses,
        mood=average_mood,
        friends=most_common_friends,
        chart="mood_chart.png"
    )


# ---------------- ANALYSIS PAGE ---------------- #

@app.route('/analysis')
def analysis():
    return render_template("analysis.html")


# ---------------- ABOUT PAGE ---------------- #

@app.route('/about')
def about():
    return render_template("about.html")


# ---------------- WELL-BEING PAGE ---------------- #

@app.route('/wellbeing')
def wellbeing():
    return render_template("wellbeing.html")


# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    app.run(debug=True)