from flask import Flask, request, render_template
from collections import Counter
import re

app = Flask(__name__)

def count_words(text):
    # Lowercase and find words only
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form["text"]
        word_counts = count_words(text)
        return render_template("result.html", counts=word_counts.items())
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
