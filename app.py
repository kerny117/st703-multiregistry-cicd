from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Assignment 4: Docker Hub, ACR, and Azure auto deploy are live."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
