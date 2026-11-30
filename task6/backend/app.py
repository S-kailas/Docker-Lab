from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS so the separate frontend can talk to this API
CORS(app)

# Replace user, password, and dbname with your PostgreSQL credentials
app.config['SQLALCHEMY_DATABASE_URI'] = \
    'postgresql+psycopg2://user:password1@db:5432/items_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

# Create tables automatically changed to init_db.py
#with app.app_context():
 #   db.create_all()

# GET all items
@app.route('/items', methods=['GET'])
def get_items():
    items = Item.query.all()
    return jsonify([{'id': item.id, 'name': item.name} for item in items])

# POST a new item
@app.route('/items', methods=['POST'])
def add_item():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({'error': 'Item name is required'}), 400
    
    new_item = Item(name=data['name'])
    db.session.add(new_item)
    db.session.commit()
    
    return jsonify({'id': new_item.id, 'name': new_item.name}), 201

if __name__ == '__main__':
    app.run(port=5000, debug=True)
