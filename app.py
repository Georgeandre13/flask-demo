from flask import Flask
import socket

app = Flask(__name__)

VERSION = "1.0"

@app.route("/")
def index():
    return f"""
    <h1>Hello from Flask!</h1>
    <p>Version: {VERSION}</p>
    <p>Pod: {socket.gethostname()}</p>
    """

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
