# TaskManager Microservice

This is a simple TaskManager microservice built with Flask, SQLAlchemy, and PostgreSQL, containerized using Docker and Docker Compose.

## Features

-   **User Management:** Create, read, update, and delete users.
-   **Task Management:** Create, read, update, and delete tasks, associated with users.
-   **RESTful API:** All operations are exposed via a RESTful API.
-   **Containerized:** The application and its database run in Docker containers.

## Project Structure

```
TaskManager/
├── app/
│   ├── __init__.py        (To make 'app' a Python package)
│   ├── main.py            (Main Flask application with API routes)
│   ├── models.py          (SQLAlchemy models for User and Task)
│   ├── database.py        (Database engine and session setup)
│   └── requirements.txt   (Python dependencies for the application)
├── Dockerfile             (Docker image definition for the Flask application)
├── docker-compose.yml     (Docker Compose configuration for services)
├── wait-for-it.sh         (Script to wait for PostgreSQL to be ready)
├── .gitignore             (Specifies intentionally untracked files to ignore)
└── README.md              (Project README file)
```

## Setup and Running

1.  **Prerequisites:**
    *   Docker and Docker Compose installed on your system.

2.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd TaskManager
    ```

3.  **Build and run the containers:**
    ```bash
    docker-compose up --build -d
    ```
    This command will:
    *   Build the Docker image for the Flask application.
    *   Start the PostgreSQL database container.
    *   Start the Flask application container, waiting for the database to be ready.

4.  **Access the API:**
    The Flask microservice will be running on `http://localhost:5001`. You can use a tool like [Postman](https://www.postman.com/) or `curl` to interact with the API endpoints.

## API Endpoints

All endpoints are prefixed with `http://localhost:5001`.

### Users

-   **Create User**
    *   `POST /users`
    *   **Body:** `{"username": "newuser"}`
    *   **Response:** `201 Created`, returns the new user object.

-   **Get All Users**
    *   `GET /users`
    *   **Response:** `200 OK`, returns a list of user objects.

-   **Get User by ID**
    *   `GET /users/<user_id>`
    *   **Response:** `200 OK`, returns the user object, or `404 Not Found`.

-   **Update User**
    *   `PUT /users/<user_id>`
    *   **Body:** `{"username": "updatedusername"}`
    *   **Response:** `200 OK`, returns the updated user object, or `404 Not Found`, `409 Conflict`.

-   **Delete User**
    *   `DELETE /users/<user_id>`
    *   **Response:** `204 No Content` (success), or `404 Not Found`. Associated tasks are also deleted.

### Tasks

-   **Create Task**
    *   `POST /tasks`
    *   **Body:** `{"title": "Buy groceries", "user_id": 1, "description": "Milk, eggs, bread", "completed": false}`
    *   **Response:** `201 Created`, returns the new task object, or `400 Bad Request`, `404 Not Found` (if user_id does not exist).

-   **Get All Tasks**
    *   `GET /tasks`
    *   **Response:** `200 OK`, returns a list of task objects.

-   **Get Task by ID**
    *   `GET /tasks/<task_id>`
    *   **Response:** `200 OK`, returns the task object, or `404 Not Found`.

-   **Update Task**
    *   `PUT /tasks/<task_id>`
    *   **Body:** `{"title": "Finish report", "completed": true}` (fields are optional)
    *   **Response:** `200 OK`, returns the updated task object, or `404 Not Found`, `400 Bad Request`.

-   **Delete Task**
    *   `DELETE /tasks/<task_id>`
    *   **Response:** `204 No Content` (success), or `404 Not Found`.

## Stopping the Services

To stop and remove the containers, networks, and volumes:
```bash
docker-compose down
```
To stop the containers without removing them:
```bash
docker-compose stop
```
