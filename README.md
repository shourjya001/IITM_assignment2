# IITM Assignment 2 - Basic Backend API & Docker Deployment

This repository contains the solution for the "Basic Backend API & Docker Deployment" assignment. It uses **Flask** as the backend framework to fulfill the assignment requirements.

## Files
- `app.py`: The Flask backend API containing the endpoints.
- `requirements.txt`: The dependencies required for the project.
- `Dockerfile`: The instructions to containerize the application.

## Endpoints
- `GET /`: Returns a basic greeting message.
- `GET /data`: Returns a sample JSON array of books.
- `GET /data/<id>`: Returns a specific book by ID.
- `POST /data`: Adds a new book to the array.

## Running Locally (Without Docker)
1. Install dependencies: `pip install -r requirements.txt`
2. Run the application: `python app.py`

## Running with Docker
1. **Build the image**: 
   ```bash
   docker build -t my-flask-app .
   ```
2. **Run the container**:
   ```bash
   docker run -p 5000:5000 my-flask-app
   ```
3. Open your browser or Postman and verify the endpoints at `http://localhost:5000/` and `http://localhost:5000/data`.

## Important Reminder for Submission (Screencast)
Do not forget to record and upload the required screencast video to this repository!
The video must explain:
- API code
- Dockerfile
- Image build process
- Container run command
- Working output

> Note: If the video is large, consider using Git LFS to push it to the repository.
