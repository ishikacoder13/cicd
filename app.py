from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>End-to-End CI/CD Pipeline</h1>
    <h2>Cloud Computing and DevOps Project</h2>
    <p>My first application is running successfully!</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "CI/CD Project"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
