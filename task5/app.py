import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
import psycopg2
from psycopg2.extras import RealDictCursor

# Load environment variables from .env if present
load_dotenv()

app = Flask(__name__)

DB_URL = os.getenv("DATABASE_URL")


def get_db_connection():
  return psycopg2.connect(DB_URL, cursor_factory=RealDictCursor)


def init_db():
  conn = get_db_connection()
  cur = conn.cursor()
  cur.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            quantity INTEGER NOT NULL
        );
    """)
  conn.commit()
  cur.close()
  conn.close()


# Initialize table on startup
init_db()


@app.route("/", methods=["GET"])
def index():
  return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
  return jsonify({"status": "ok"}), 200


@app.route("/items", methods=["GET"])
def get_items():
  conn = get_db_connection()
  cur = conn.cursor()
  cur.execute("SELECT id, name, quantity FROM items ORDER BY id DESC;")
  items = cur.fetchall()
  cur.close()
  conn.close()
  return jsonify(items), 200


@app.route("/items", methods=["POST"])
def create_item():
  data = request.get_json()
  if not data or "name" not in data or "quantity" not in data:
    return jsonify({"error": "Name and quantity are required"}), 400

  name = str(data["name"]).strip()
  try:
    quantity = int(data["quantity"])
  except ValueError:
    return jsonify({"error": "Quantity must be an integer"}), 400

  if not name:
    return jsonify({"error": "Name cannot be empty"}), 400

  conn = get_db_connection()
  cur = conn.cursor()
  cur.execute(
      "INSERT INTO items (name, quantity) VALUES (%s, %s) RETURNING id, name,"
      " quantity;",
      (name, quantity),
  )
  new_item = cur.fetchone()
  conn.commit()
  cur.close()
  conn.close()

  return jsonify(new_item), 201


if __name__ == "__main__":
  host = os.getenv("FLASK_HOST", "0.0.0.0")
  port = int(os.getenv("FLASK_PORT", "5000"))
  debug = os.getenv("FLASK_DEBUG", "False").lower() in ("true", "1", "yes")
  app.run(host=host, port=port, debug=debug)
