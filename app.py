import os
from flask import Flask, request

app = Flask(__name__)

# Directory where our Docker volume is mounted
DATA_DIR = "/app/data"
HISTORY_FILE = os.path.join(DATA_DIR, "history.txt")

# Create the directory if it does not exist
os.makedirs(DATA_DIR, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def love_calculator():
    score = None

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]

        score = sum(ord(c) for c in name1 + name2) % 101

        # Save each calculation to the history file
        with open(HISTORY_FILE, "a", encoding="utf-8") as file:
            file.write(f"{name1} + {name2}: {score}%\n")

    return f"""
    <html>
    <body style="font-family: Arial; text-align: center; margin-top: 80px;">
        <h1>❤️ Love Calculator ❤️</h1>
        <form method="POST">
            <input name="name1" placeholder="Your name" required>
            <input name="name2" placeholder="Partner's name" required>
            <button type="submit">Calculate Love</button>
        </form>
        <h2>{f'Love score: {score}%' if score is not None else ''}</h2>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
