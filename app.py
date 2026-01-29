from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from datetime import datetime
import dateutil.parser

app = Flask(__name__)

# MongoDB Connection
try:
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000)
    db = client['webhook_db']
    collection = db['events']
    # Trigger connection to check if it works
    client.server_info()
except Exception as e:
    print(f"MongoDB Connection Error: {e}")
    collection = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    event_type = request.headers.get('X-GitHub-Event')
    
    event_data = None

    if event_type == 'push':
        # Handle PUSH
        author = data['pusher']['name']
        to_branch = data['ref'].split('/')[-1]
        timestamp = data['head_commit']['timestamp']
        request_id = data['head_commit']['id']
        
        # Format timestamp to be more readable if needed, but requirements say "1st April 2021 - 9:30 PM UTC"
        # We will store the raw ISO string for sorting and format it on the frontend or here.
        # Let's format it here to match the sample exactly if possible, or just store ISO and format in UI.
        # The requirement says "Format: {author} pushed to {to_branch} on {timestamp}"
        # Sample: "Travis" pushed to "staging" on 1st April 2021 - 9:30 PM UTC
        
        event_data = {
            "request_id": request_id,
            "author": author,
            "action": "PUSH",
            "from_branch": None,
            "to_branch": to_branch,
            "timestamp": timestamp
        }

    elif event_type == 'pull_request':
        action = data['action']
        pr = data['pull_request']
        author = pr['user']['login']
        from_branch = pr['head']['ref']
        to_branch = pr['base']['ref']
        timestamp = pr['updated_at']
        request_id = str(pr['id'])

        if action == 'closed' and pr['merged']:
            # Handle MERGE
            event_data = {
                "request_id": request_id,
                "author": author,
                "action": "MERGE",
                "from_branch": from_branch,
                "to_branch": to_branch,
                "timestamp": timestamp
            }
        elif action in ['opened', 'reopened', 'synchronize']:
             # Handle PULL_REQUEST
            event_data = {
                "request_id": request_id,
                "author": author,
                "action": "PULL_REQUEST",
                "from_branch": from_branch,
                "to_branch": to_branch,
                "timestamp": timestamp
            }

    if event_data:
        if collection is not None:
            try:
                collection.insert_one(event_data)
                return jsonify({"status": "success", "message": "Event received"}), 200
            except Exception as e:
                return jsonify({"status": "error", "message": str(e)}), 500
        else:
            return jsonify({"status": "error", "message": "Database not connected"}), 500
    
    return jsonify({"status": "ignored", "message": "Event type not handled"}), 200

@app.route('/api/events', methods=['GET'])
def get_events():
    if collection is None:
        return jsonify([])
    # Fetch latest 10 events, sorted by timestamp descending
    events = list(collection.find({}, {'_id': 0}).sort('timestamp', -1).limit(10))
    return jsonify(events)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
