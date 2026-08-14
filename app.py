from flask import Flask, render_template, request
from search_engine import search_problems

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    query = request.args.get("q", "")

    results = []

    if query:
        results = search_problems(query)

    return render_template(
        "index.html",
        query=query,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)