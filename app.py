from flask import Flask, jsonify

app = Flask(__name__)

# Data dummy 5 sensor kelembapan
data_sensor = [
    {"id": 1, "kelembapan": 65.4},
    {"id": 2, "kelembapan": 70.1},
    {"id": 3, "kelembapan": 58.9},
    {"id": 4, "kelembapan": 62.0},
    {"id": 5, "kelembapan": 75.3},
]


@app.route("/sensor", methods=["GET"])
def get_sensor():
    return jsonify(data_sensor), 200


if __name__ == "__main__":
    app.run(debug=True)