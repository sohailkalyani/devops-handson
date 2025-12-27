from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, World from Dockerized Python!"

@app.route("/health")
def health():
    return jsonify(status="ok", message="Service is healthy")

@app.route("/api")
def api():
    return jsonify(data="This is backend API response")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
