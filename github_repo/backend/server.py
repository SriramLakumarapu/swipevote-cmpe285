from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), 'votes.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            image_url TEXT NOT NULL,
            category TEXT
        );
        CREATE TABLE IF NOT EXISTS votes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            item_id INTEGER NOT NULL,
            choice TEXT NOT NULL CHECK(choice IN ('yes','no')),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(session_id, item_id)
        );
    ''')
    conn.commit()
    conn.close()

@app.route('/items', methods=['GET'])
def get_items():
    conn = get_db()
    items = conn.execute('SELECT * FROM items ORDER BY id').fetchall()
    conn.close()
    return jsonify([dict(row) for row in items])

@app.route('/vote', methods=['POST'])
def post_vote():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No JSON body'}), 400
    
    item_id = data.get('itemId')
    choice = data.get('choice')
    session_id = data.get('sessionId')

    if not item_id or not choice or not session_id:
        return jsonify({'error': 'Missing required fields: itemId, choice, sessionId'}), 400
    if choice not in ['yes', 'no']:
        return jsonify({'error': 'choice must be "yes" or "no"'}), 400
    if not isinstance(session_id, str) or len(session_id) > 100:
        return jsonify({'error': 'Invalid sessionId'}), 400

    try:
        conn = get_db()
        conn.execute(
            'INSERT OR IGNORE INTO votes (session_id, item_id, choice) VALUES (?, ?, ?)',
            (session_id, item_id, choice)
        )
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/results', methods=['GET'])
def get_results():
    conn = get_db()
    results = conn.execute('''
        SELECT 
            i.id,
            i.title,
            i.description,
            i.image_url,
            i.category,
            COUNT(CASE WHEN v.choice = 'yes' THEN 1 END) AS yes_count,
            COUNT(CASE WHEN v.choice = 'no' THEN 1 END) AS no_count,
            COUNT(v.id) AS total_votes
        FROM items i
        LEFT JOIN votes v ON i.id = v.item_id
        GROUP BY i.id
        ORDER BY yes_count DESC
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in results])

if __name__ == '__main__':
    init_db()
    print("SwipeVote backend running on http://localhost:3001")
    app.run(port=3001, debug=False)
