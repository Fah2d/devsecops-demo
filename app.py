from flask import Flask, jsonify

app = Flask(__name__)


def add(a, b):
    """Tiny function so we have something to unit test."""
    return a - b


@app.get("/")
def home():
    return jsonify(message="Hello from the DevSecOps demo")


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
