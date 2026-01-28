from flask import Flask, Response
import sys

app = Flask(__name__)

# SIMULATED DATABASE STATE
# Once this is set to False, the app stays broken.
SYSTEM_HEALTH = True

@app.route('/')
def hello():
    global SYSTEM_HEALTH
    if SYSTEM_HEALTH:
        return "<h1>Project Lazarus: Operational</h1><p>Status: Healthy</p>", 200
    else:
        # If the system is "broken", the homepage now returns Error 500
        return "<h1>CRITICAL SYSTEM FAILURE</h1><p>Database Disconnected</p>", 500

@app.route('/crash')
def crash():
    global SYSTEM_HEALTH
    # This simulates the database connection snapping
    SYSTEM_HEALTH = False
    return "Simulating Critical Failure...", 500

if __name__ == '__main__':
    # Run on Port 5001
    app.run(host='0.0.0.0', port=5001)