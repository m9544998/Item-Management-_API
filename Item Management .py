from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
DATABASE = "items.db"
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS items(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()
init_db()
@app.route("/items", methods=["POST"])
def add_item():
    data = request.get_json()
    if not data or not data.get("item_name"):
        return jsonify({
            "error": "item_name is required"
        }), 400

    try:
        conn = get_db()

        cursor = conn.execute(
            "INSERT INTO items(item_name) VALUES(?)",
            (data["item_name"],)
        )

        conn.commit()
        item_id = cursor.lastrowid
        conn.close()

        return jsonify({
            "message": "Item added successfully",
            "item_id": item_id
        }), 201

    except sqlite3.Error as e:
        return jsonify({
            "error": str(e)
        }), 500
@app.route("/items", methods=["GET"])
def get_items():

    try:
        conn = get_db()
        items = conn.execute(
            "SELECT * FROM items"
        ).fetchall()

        conn.close()

        return jsonify([
            dict(item)
            for item in items
        ])

    except sqlite3.Error as e:
        return jsonify({
            "error": str(e)
        }), 500
@app.route("/items/<int:id>", methods=["GET"])
def get_item(id):

    try:
        conn = get_db()

        item = conn.execute(
            "SELECT * FROM items WHERE id=?",
            (id,)
        ).fetchone()

        conn.close()

        if item is None:
            return jsonify({
                "error": "Item not found"
            }), 404

        return jsonify(dict(item))

    except sqlite3.Error as e:
        return jsonify({
            "error": str(e)
        }), 500
@app.route("/items/<int:id>", methods=["DELETE"])
def delete_item(id):
    try:
        conn = get_db()
        item = conn.execute(
            "SELECT * FROM items WHERE id=?",
            (id,)
        ).fetchone()

        if item is None:
            conn.close()

            return jsonify({
                "error": "Item not found"
            }), 404

        conn.execute(
            "DELETE FROM items WHERE id=?",
            (id,)
        )

        conn.commit()
        conn.close()
        return jsonify({
            "message": "Item deleted"
        })
    except sqlite3.Error as e:
        return jsonify({
            "error": str(e)
        }), 500
if __name__ == "__main__":
    app.run(debug=True)