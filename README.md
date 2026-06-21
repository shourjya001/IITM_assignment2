# 📚 Books Backend API & Docker Deployment

A robust, lightweight backend API built with **Flask** and containerized using **Docker**. This project is part of the IITM Assignment 2.

---

## 🎯 Objective

This repository demonstrates the ability to:
1. Build a basic backend REST API using a Python framework (Flask).
2. Containerize the application using Docker for a seamless deployment experience.
3. Serve the application reliably using Gunicorn, a Python WSGI HTTP Server.

---

## 🛠️ Technology Stack

- **Backend Framework:** Python / Flask
- **Production Server:** Gunicorn
- **Containerization:** Docker

---

## 🚀 API Endpoints

The API is built around managing a simple collection of books.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Returns a welcome message and verifies the API is up. |
| `GET` | `/data` | Retrieves the complete list of all books in the database. |
| `GET` | `/data/<id>` | Retrieves details for a specific book by its `id`. |
| `POST` | `/data` | Adds a new book to the database. |

### Sample Responses

**`GET /`**
```json
{
  "message": "Hello World - Welcome to the Flask API!"
}
```

**`GET /data`**
```json
[
  {
    "author": "George Orwell",
    "id": 1,
    "title": "1984"
  },
  {
    "author": "Harper Lee",
    "id": 2,
    "title": "To Kill a Mockingbird"
  }
]
```

---

## 🐳 Running the Application with Docker (Recommended)

To run this application inside a Docker container, ensure you have [Docker](https://docs.docker.com/get-docker/) installed.

1. **Build the Docker Image:**
   ```bash
   docker build -t flask-books-api .
   ```

2. **Run the Container:**
   Map the container's port `5000` to your host's port `5000`.
   ```bash
   docker run -p 5000:5000 flask-books-api
   ```

3. **Verify the API:**
   Open your browser or Postman and navigate to:
   - `http://localhost:5000/`
   - `http://localhost:5000/data`

---

## 💻 Running Locally (Without Docker)

If you prefer to run the application directly on your local machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shourjya001/IITM_assignment2.git
   cd IITM_assignment2
   ```

2. **Install the dependencies:**
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application:**
   ```bash
   python app.py
   ```

---

## 📹 Screencast Submission

> **Note for evaluation:** The required screencast video demonstrating the API code, Dockerfile, build process, and execution will be uploaded to this repository. If the file size exceeds standard limits, it will be uploaded using Git LFS.
