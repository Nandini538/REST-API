
from flask import Flask, request, jsonify
app = Flask(__name__)
users = {
    1: {"name": "Nandini", "age": 21},
    2: {"name": "Rahul", "age": 22}
}
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    if not data or 'name' not in data or 'age' not in data:
        return jsonify({"error": "Name and age are required"}), 400
    user_id = max(users.keys(), default=0) + 1
    users[user_id] = {
        "name": data['name'],
        "age": data['age']
    }
    return jsonify({
        "message": "User added successfully",
        "user_id": user_id,
        "user": users[user_id]
    }), 201
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    if 'name' in data:
        users[user_id]['name'] = data['name']
    if 'age' in data:
        users[user_id]['age'] = data['age']
    return jsonify({
        "message": "User updated successfully",
        "user": users[user_id]
    }), 200
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    deleted_user = users.pop(user_id)
    return jsonify({
        "message": "User deleted successfully",
        "user": deleted_user
    }), 200
if __name__ == '__main__':
    app.run(debug=True)
