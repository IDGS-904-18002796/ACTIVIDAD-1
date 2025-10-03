from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def index():
    url = "https://dragonball-api.com/api/characters"
    response = requests.get(url)

    if response.status_code == 200:
        personajes = response.json()["items"]
    else:
        personajes = []

    return render_template("index.html", personajes=personajes)

if __name__ == "__main__":
    app.run(debug=True)
