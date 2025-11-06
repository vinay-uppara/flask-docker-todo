from flask import Flask, request, jsonify

app = Flask(__name__)

# simple in-memory todo list (for learning only)
todos = [
    {"id": 1, "task": "Learn Docker"},
    {"id": 2, "task": "Build a Flask app"}
]

@app.route("/")
def home():
    return "Hello from Flask in Docker!"

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()
    if not data or "task" not in data:
        return jsonify({"error": "task field required"}), 400
    new_id = max(t["id"] for t in todos) + 1 if todos else 1
    todo = {"id": new_id, "task": data["task"]}
    todos.append(todo)
    return jsonify(todo), 201

if __name__ == "__main__":
    # host=0.0.0.0 so container accepts external connections
    app.run(host="0.0.0.0", port=5000, debug=False)
