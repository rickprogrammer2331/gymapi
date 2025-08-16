from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
DB_PATH = "members.db"


@app.route('/member', methods=['GET'])
def get_member():
    member_id = request.args.get('id')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT name, membership, expiry FROM members WHERE id=?', (member_id,))
    row = c.fetchone()
    conn.close()
    if row:
        details = {'name': row[0], 'membership': row[1], 'expiry': row[2]}
        return jsonify({'status': 'success', 'details': details})
    else:
        return jsonify({'status': 'error', 'message': 'No member found with that ID.'}), 404

@app.route('/add_member', methods=['get'])
def add_member():
    member_id = request.args.get('id')
    name = request.args.get('name')
    membership = request.args.get('membership')
    expiry = request.args.get('expiry')
    if not all([member_id, name, membership, expiry]):
        return jsonify({'status': 'error', 'message': 'Missing fields'}), 400

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute('INSERT INTO members VALUES (?, ?, ?, ?)', (member_id, name, membership, expiry))
        conn.commit()
        conn.close()

        return jsonify({'status': 'success', 'message': 'Member added'})
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'status': 'error', 'message': 'Member ID already exists'}), 409

