"""
Mock API Server for UI Automation Testing
Provides endpoints to test various UI interactions
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)

# In-memory storage for demonstration
users_db = []
items_db = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Mouse", "price": 29.99},
    {"id": 3, "name": "Keyboard", "price": 79.99},
]

@app.route('/')
def home():
    return jsonify({
        "message": "Mock API Server is running",
        "endpoints": [
            "/api/users",
            "/api/login",
            "/api/items",
            "/api/submit-form",
            "/api/search",
            "/api/upload"
        ]
    })

@app.route('/api/users', methods=['GET', 'POST'])
def users():
    if request.method == 'GET':
        return jsonify({"users": users_db, "count": len(users_db)})
    
    elif request.method == 'POST':
        data = request.json
        user = {
            "id": len(users_db) + 1,
            "name": data.get('name'),
            "email": data.get('email'),
            "created_at": datetime.now().isoformat()
        }
        users_db.append(user)
        return jsonify({"message": "User created successfully", "user": user}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # Simple mock authentication
    if username == 'admin' and password == 'password123':
        return jsonify({
            "success": True,
            "message": "Login successful",
            "token": "mock-jwt-token-12345",
            "user": {"username": username, "role": "admin"}
        })
    else:
        return jsonify({
            "success": False,
            "message": "Invalid credentials"
        }), 401

@app.route('/api/items', methods=['GET'])
def get_items():
    category = request.args.get('category', 'all')
    return jsonify({
        "items": items_db,
        "category": category,
        "total": len(items_db)
    })

@app.route('/api/submit-form', methods=['POST'])
def submit_form():
    data = request.json
    # Simulate processing delay
    time.sleep(0.5)
    return jsonify({
        "success": True,
        "message": "Form submitted successfully",
        "data": data,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    results = [item for item in items_db if query.lower() in item['name'].lower()]
    return jsonify({
        "query": query,
        "results": results,
        "count": len(results)
    })

@app.route('/api/upload', methods=['POST'])
def upload():
    if 'file' in request.files:
        file = request.files['file']
        return jsonify({
            "success": True,
            "message": "File uploaded successfully",
            "filename": file.filename
        })
    return jsonify({
        "success": False,
        "message": "No file provided"
    }), 400

@app.route('/api/status/<status_code>', methods=['GET'])
def get_status(status_code):
    """Endpoint to test different HTTP status codes"""
    code = int(status_code)
    return jsonify({"status": code, "message": f"Status code {code}"}), code

if __name__ == '__main__':
    print("🚀 Mock API Server starting on http://localhost:5000")
    app.run(debug=True, port=5000, threaded=True)
