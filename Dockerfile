FROM python:3.9-slim

WORKDIR /app

# System dependencies for MySQL client and build tools
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir gunicorn

# Download NLTK tokenizer data (both classic and newer format)
RUN python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('punkt_tab', quiet=True)"

# Copy source code
COPY . .

# Expose backend port
EXPOSE 5000

ENV FLASK_APP=backend/app.py
ENV PYTHONUNBUFFERED=1

# Use gunicorn for production serving
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "120", "backend.app:app"]
