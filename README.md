# AI Customer Support Chatbot

An intelligent customer support chatbot built using HTML, CSS, JavaScript, Python, NLP (Natural Language Processing with NLTK & PyTorch), and MySQL. 

## Features
- **Frontend**: A vibrant, modern, responsive glassmorphism UI mimicking popular chat applications. Features smooth animations and interactive typing indicators.
- **Backend API**: Flask-based RESTful API serving chatbot responses.
- **Machine Learning**: Custom Feedforward Neural Network trained on custom intents.
- **Data Persistence**: SQLite database logs user interactions, bot responses, and timestamps.
- **Cloud Ready**: Configured for deployment on Amazon Web Services (AWS) using EC2.

---

## Local Setup Instructions

### 1. Database Setup
### 1. Database Setup
The application uses SQLite. The database is stored locally in `database/chatbot.db` and is created automatically.

### 2. Python Environment & Dependencies
Require Python 3.8+
```bash
pip install -r requirements.txt
```

### 3. Model Training
Before starting the backend, you must train the NLP model on your intents.
You map intents inside `model/intents.json`. First, download the nltk 'punkt' package if you haven't:
```python
import nltk
nltk.download('punkt')
```
Run the training script:
```bash
python model/train.py
```
This will generate a `data.pth` file containing the PyTorch model weights.

### 4. Start the Backend API
```bash
python backend/app.py
```
The server will start on `http://127.0.0.1:5000`.

### 5. Launch the Frontend
Simply open `frontend/index.html` in your web browser. 
Type a message and see the AI chatbot respond!

---

## AWS Deployment Guide

### Architecture
- **AWS EC2 (Elastic Compute Cloud)**: Hosts the Python Flask backend and ML Model.
- **AWS RDS (Relational Database Service)**: Managed MySQL database for chat history.
- **AWS S3 or CloudFront (Optional)**: Can host the static frontend HTML/CSS/JS files.

### Steps to Deploy:

**1. Set up EC2 Backend Server:**
- Launch an Ubuntu EC2 instance.
- SSH into your instance.
- Install Python, pip, and required system libraries.
- Clone this repository onto the instance.
- Run `pip install -r requirements.txt`.
- Start the server using `gunicorn`:
  ```bash
  pip install gunicorn
  gunicorn --bind 0.0.0.0:5000 backend.app:app
  ```
- *Ensure EC2 Security Groups allow inbound traffic on port `5000` (or 80 if setting up Nginx reverse proxy).*

**3. Frontend Deployment:**
- You can host the frontend folder `frontend/` on an S3 Bucket enabled for "Static Website Hosting".
- Update `frontend/app.js` and change the `fetch` URL from `http://127.0.0.1:5000/chat` to `http://<YOUR_EC2_PUBLIC_IP>:5000/chat`.

Enjoy your AI-powered scalable customer support system!
