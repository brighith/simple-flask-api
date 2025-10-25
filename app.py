from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Learn Flask"},
    {"id": 2, "title": "Update GitHub profile"}
]

@app.route('/')
def home():
    return jsonify({"message": "Simple Flask API is running"})

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/add', methods=['POST'])
def add_task():
    new_task = request.json
    tasks.append(new_task)
    return jsonify({"message": "Task added", "task": new_task})

@app.route('/update/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    updated = request.json
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated.get("title", task["title"])
            return jsonify({"message": "Task updated", "task": task})
    return jsonify({"message": "Task not found"}), 404

@app.route('/delete/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message": "Task deleted"})

if __name__ == '__main__':
    app.run(debug=True)
