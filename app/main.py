from flask import Flask, jsonify, request
from sqlalchemy.exc import SQLAlchemyError
from app.database import Session, init_db
from app.models import User, Task

app = Flask(__name__)

# --- User Endpoints ---

@app.route('/users', methods=['POST'])
def create_user():
    session = Session()
    try:
        data = request.get_json()
        if not data or not 'username' in data:
            return jsonify({"error": "Username is required"}), 400
        
        if session.query(User).filter_by(username=data['username']).first():
            return jsonify({"error": "User with this username already exists"}), 409

        new_user = User(username=data['username'])
        session.add(new_user)
        session.commit()
        return jsonify(new_user.to_dict()), 201
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/users', methods=['GET'])
def get_users():
    session = Session()
    try:
        users = session.query(User).all()
        return jsonify([user.to_dict() for user in users]), 200
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if user:
            return jsonify(user.to_dict()), 200
        return jsonify({"error": "User not found"}), 404
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        data = request.get_json()
        if not data or not 'username' in data:
            return jsonify({"error": "Username is required"}), 400
        
        existing_user = session.query(User).filter(User.username == data['username'], User.id != user_id).first()
        if existing_user:
            return jsonify({"error": "User with this username already exists"}), 409

        user.username = data['username']
        session.commit()
        return jsonify(user.to_dict()), 200
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    session = Session()
    try:
        user = session.query(User).get(user_id)
        if not user:
            return jsonify({"error": "User not found"}), 404
        
        session.query(Task).filter_by(user_id=user_id).delete()
        
        session.delete(user)
        session.commit()
        return jsonify({"message": "User and associated tasks deleted"}), 204
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

# --- Task Endpoints ---

@app.route('/tasks', methods=['POST'])
def create_task():
    session = Session()
    try:
        data = request.get_json()
        if not data or not 'title' in data or not 'user_id' in data:
            return jsonify({"error": "Title and user_id are required"}), 400
        
        user = session.query(User).get(data['user_id'])
        if not user:
            return jsonify({"error": "User not found"}), 404

        new_task = Task(
            title=data['title'],
            description=data.get('description', ''),
            user_id=data['user_id'],
            completed=data.get('completed', False)
        )
        session.add(new_task)
        session.commit()
        return jsonify(new_task.to_dict()), 201
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/tasks', methods=['GET'])
def get_tasks():
    session = Session()
    try:
        tasks = session.query(Task).all()
        return jsonify([task.to_dict() for task in tasks]), 200
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    session = Session()
    try:
        task = session.query(Task).get(task_id)
        if task:
            return jsonify(task.to_dict()), 200
        return jsonify({"error": "Task not found"}), 404
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    session = Session()
    try:
        task = session.query(Task).get(task_id)
        if not task:
            return jsonify({"error": "Task not found"}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided for update"}), 400

        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'completed' in data:
            task.completed = data['completed']
        if 'user_id' in data:
            user = session.query(User).get(data['user_id'])
            if not user:
                return jsonify({"error": "User not found"}), 404
            task.user_id = data['user_id']
        
        session.commit()
        return jsonify(task.to_dict()), 200
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    session = Session()
    try:
        task = session.query(Task).get(task_id)
        if not task:
            return jsonify({"error": "Task not found"}), 404
        
        session.delete(task)
        session.commit()
        return jsonify({"message": "Task deleted"}), 204
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

if __name__ == '__main__':
    init_db() # Initialize database tables
    app.run(debug=True, host='0.0.0.0', port=5001)
