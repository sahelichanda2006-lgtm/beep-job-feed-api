
from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)


@app.route("/jobs", methods=["GET"])
def get_jobs():
    jobs = load()

    city = request.args.get("city")
    role_contains = request.args.get("q")

    results = search(
        jobs,
        city=city,
        role_contains=role_contains,
        fresher_only=True
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
