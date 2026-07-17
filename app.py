from flask import Flask, render_template, request
from scraper import scrape_website
from summarizer import summarize

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""

    if request.method == "POST":

        url = request.form["url"]

        article = scrape_website(url)

        if article:
            summary = summarize(article)
        else:
            summary = "Unable to fetch the webpage."

    return render_template(
        "index.html",
        summary=summary
    )


if __name__ == "__main__":
    app.run(debug=True)