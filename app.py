from flask import Flask
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>AWS Docker Monitoring Project</h1>
    <h3>Project 1 - DevOps Resume Project</h3>
    <p><b>Hostname:</b> {socket.gethostname()}</p>
    <p><b>Current Time:</b> {datetime.datetime.now()}</p>
    """

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "hostname": socket.gethostname(),
        "time": str(datetime.datetime.now())
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)