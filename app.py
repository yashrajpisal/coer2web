"""
Simple Flask backend for the Snake game.
Serves a single page with the Snake game rendered on an HTML5 Canvas.
"""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    """Render the main game page."""
    return render_template("index.html")


if __name__ == "__main__":
    # Run in debug mode for easy development; host='0.0.0.0' makes it accessible on your network.
    app.run(debug=True, host="0.0.0.0", port=5000)
