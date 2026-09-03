"""Entry point for the Fantasy Football Manager Flask application."""

from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
def home():
    """Display the Fantasy Football Manager homepage."""
    return render_template("index.html", active_page="home")


@app.route("/roster")
def roster():
    """Display the user's fantasy roster."""
    players = [
        {"name": "Lamar Jackson", "position": "QB", "team": "BAL", "status": "Starter"},
        {"name": "Bijan Robinson", "position": "RB", "team": "ATL", "status": "Starter"},
        {"name": "Justin Jefferson", "position": "WR", "team": "MIN", "status": "Starter"},
        {"name": "Sam LaPorta", "position": "TE", "team": "DET", "status": "Starter"},
    ]
    return render_template("roster.html", active_page="roster", players=players)


@app.route("/players")
def players():
    """Display available fantasy football players."""
    player_pool = [
        {"name": "Josh Allen", "position": "QB", "team": "BUF", "projection": "24.8"},
        {"name": "Saquon Barkley", "position": "RB", "team": "PHI", "projection": "19.6"},
        {"name": "Ja'Marr Chase", "position": "WR", "team": "CIN", "projection": "18.9"},
        {"name": "George Kittle", "position": "TE", "team": "SF", "projection": "13.4"},
    ]
    return render_template("players.html", active_page="players", players=player_pool)


@app.route("/reports")
def reports():
    """Display a weekly fantasy performance report."""
    leaders = [
        {"rank": 1, "name": "Lamar Jackson", "position": "QB", "points": "28.4"},
        {"rank": 2, "name": "Justin Jefferson", "position": "WR", "points": "22.7"},
        {"rank": 3, "name": "Bijan Robinson", "position": "RB", "points": "20.1"},
    ]
    return render_template("reports.html", active_page="reports", leaders=leaders)


if __name__ == "__main__":
    app.run(debug=True)
