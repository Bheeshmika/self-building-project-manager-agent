README.md
================

# Skincare Management Project

## Project Overview

This project is a skincare management application built using FastAPI for the backend and React for the frontend. It allows users to manage their skincare routines, track their progress, and receive personalized recommendations.

## Setup

### Backend

1. Install the required dependencies by running `pip install -r requirements.txt` in the project directory.
2. Create a new SQLite database by running `python db.py` in the project directory.
3. Run the FastAPI application by running `uvicorn main:app --host 0.0.0.0 --port 8000` in a new terminal window.

### Frontend

1. Install the required dependencies by running `npm install` in the frontend directory.
2. Start the development server by running `npm start` in the frontend directory.

## Run Instructions

1. Open a web browser and navigate to `http://localhost:3000` to access the frontend application.
2. The application will connect to the backend API running on `http://localhost:8000`.
3. You can use the frontend application to create, read, update, and delete skincare routines, as well as view personalized recommendations.

## API Endpoints

The backend API exposes the following endpoints:

* `GET /users`: Retrieves a list of all users.
* `POST /users`: Creates a new user.
* `GET /users/{id}`: Retrieves a user by ID.
* `PUT /users/{id}`: Updates a user by ID.
* `DELETE /users/{id}`: Deletes a user by ID.

## Frontend Routes

The frontend application uses the following routes:

* `/`: The root route, which displays the user's skincare routine.
* `/create`: The route for creating a new skincare routine.
* `/update/{id}`: The route for updating a skincare routine by ID.
* `/delete/{id}`: The route for deleting a skincare routine by ID.

## API Client

The frontend application uses the `axios` library to make API requests to the backend. The API client is defined in `frontend/src/api/client.js`.

## Database Schema

The database schema is defined in `db.py`. It uses SQLAlchemy to define the database tables and relationships.

## Models

The models are defined in `models.py`. They use SQLAlchemy to define the database tables and relationships.

## Schemas

The schemas are defined in `schemas.py`. They use Pydantic to define the data structures used by the API.

## Services

The services are defined in `services/service_layer.py`. They use the database and models to implement business logic.

## Utilities

The utilities are defined in `utils.py`. They provide helper functions for logging and error handling.

## Requirements

The project requires the following dependencies:

* `fastapi`
* `sqlalchemy`
* `pydantic`
* `react`
* `axios`
* `react-router-dom`
* `react-dom`

## License

This project is licensed under the MIT License.
