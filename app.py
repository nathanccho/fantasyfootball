"""Entry point for the Fantasy Football Manager Flask application."""

from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
def home():
    """Display the Stage 1 homepage."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
