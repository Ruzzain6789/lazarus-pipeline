from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    # This is the homepage
    return "<h1>Project Lazarus: Operational</h1><p>Status: Healthy</p>"

@app.route('/crash')
def crash():
    # This endpoint deliberately crashes the app
    # We will use this later to trigger the AI
    raise ValueError("CRITICAL_FAILURE: Artificial System Crash Initiated!")

if __name__ == '__main__':
    # Run the app on port 5000
    app.run(host='0.0.0.0', port=5001)