#--- app.py ---
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, render_template_string, request, jsonify, render_template

app = Flask(__name__)

# Database configuration via Environment Variables
DB_HOST = os.environ.get("DB_HOST")
DB_NAME = os.environ.get("DB_NAME")
DB_USER = os.environ.get("DB_USER")
DB_PASSWORD = os.environ.get("DB_PASSWORD")

def get_db_connection():
    """Establishes connection to the underlying database driver."""
    return psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASSWORD
    )

@app.route("/")
def home():
    """Renders user interface shell."""
    return render_template("index.html")

@app.route("/api/posts", methods=["GET"])
def fetch_posts():
    """Gathers sorted historical blog records from storage array."""
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT id, title, summary, content, category, author_id, created_at FROM blog_posts ORDER BY id DESC;")
        records = cur.fetchall()
        cur.close()
        return jsonify(records), 200
    except Exception as e:
        return jsonify({"database_error": str(e)}), 500
    finally:
        if conn:
            conn.close()

@app.route("/api/posts", methods=["POST"])
def write_post():
    """Processes entry payload, formats unique slug identifiers, and commits row to db."""
    data = request.get_json() or {}
    title = data.get("title")
    category = data.get("category", "General")
    summary = data.get("summary")
    content = data.get("content")
    
    # URL Slug Normalization pattern
    slug = "-".join(title.lower().split())

    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Defaulting author_id to 1 for this sandbox simulation
        cur.execute(
            "INSERT INTO blog_posts (title, slug, summary, content, category, author_id) VALUES (%s, %s, %s, %s, %s, 1);",
            (title, slug, summary, content, category)
        )
        conn.commit()
        cur.close()
        return jsonify({"status": "committed"}), 201
    except Exception as e:
        return jsonify({"database_error": str(e)}), 500
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
